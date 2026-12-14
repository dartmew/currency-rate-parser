package Univer.Parser.service;

import Univer.Parser.dto.FetchResult;
import Univer.Parser.entity.CurrencyRate;
import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.simple.SimpleMeterRegistry;
import io.micrometer.observation.ObservationRegistry;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.time.LocalDate;
import java.util.List;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyList;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.times;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

@ExtendWith(MockitoExtension.class)
class CurrencyParsingServiceTest {

    @Mock
    private CbrRateSource rateSource;

    @Mock
    private CurrencyXmlParser parser;

    @Mock
    private RatePersistenceService persistenceService;

    private SimpleMeterRegistry registry;
    private CurrencyParsingService service;

    @BeforeEach
    void setUp() {
        registry = new SimpleMeterRegistry();
        service = new CurrencyParsingService(
                rateSource,
                parser,
                persistenceService,
                new ParserMetrics(registry),
                ObservationRegistry.NOOP,
                Runnable::run
        );
    }

    @Test
    void concurrentFetchRunsOnceAndSharesResult() throws Exception {
        CountDownLatch downloadStarted = new CountDownLatch(1);
        CountDownLatch releaseDownload = new CountDownLatch(1);

        when(rateSource.fetchXml()).thenAnswer(invocation -> {
            downloadStarted.countDown();
            assertTrue(releaseDownload.await(5, TimeUnit.SECONDS));
            return "<ValCurs/>";
        });
        when(parser.parse(anyString(), any(LocalDate.class)))
                .thenReturn(new CurrencyXmlParser.ParseResult(List.of(new CurrencyRate()), 0));
        when(persistenceService.replaceRates(anyList(), any(LocalDate.class))).thenReturn(1);

        ExecutorService callers = Executors.newFixedThreadPool(2);
        try {
            Future<FetchResult> first = callers.submit(service::fetchAndSaveRates);
            assertTrue(downloadStarted.await(5, TimeUnit.SECONDS));

            Future<FetchResult> second = callers.submit(service::fetchAndSaveRates);
            awaitCounter("currency.parser.tasks", "result", "coalesced", 1.0);

            releaseDownload.countDown();

            FetchResult firstResult = first.get(5, TimeUnit.SECONDS);
            FetchResult secondResult = second.get(5, TimeUnit.SECONDS);
            assertEquals(1, firstResult.savedRecords());
            assertEquals(1, secondResult.savedRecords());

            verify(rateSource, times(1)).fetchXml();
            verify(parser, times(1)).parse(anyString(), any(LocalDate.class));
            verify(persistenceService, times(1)).replaceRates(anyList(), any(LocalDate.class));
        } finally {
            releaseDownload.countDown();
            callers.shutdownNow();
        }
    }

    @Test
    void failedFetchReleasesInFlightEntry() {
        when(rateSource.fetchXml())
                .thenThrow(new IllegalStateException("source is down"))
                .thenReturn("<ValCurs/>");
        when(parser.parse(anyString(), any(LocalDate.class)))
                .thenReturn(new CurrencyXmlParser.ParseResult(List.of(new CurrencyRate()), 0));
        when(persistenceService.replaceRates(anyList(), any(LocalDate.class))).thenReturn(1);

        assertThrows(IllegalStateException.class, service::fetchAndSaveRates);
        FetchResult result = service.fetchAndSaveRates();

        assertEquals(1, result.savedRecords());
        verify(rateSource, times(2)).fetchXml();
        assertEquals(1.0, counter("currency.parser.tasks", "result", "error").count());
        assertEquals(1.0, counter("currency.parser.tasks", "result", "success").count());
        assertNotNull(registry.find("currency.parser.records").tag("result", "saved").counter());
    }

    private void awaitCounter(String name, String tagKey, String tagValue, double expected)
            throws InterruptedException {
        Counter counter = counter(name, tagKey, tagValue);
        long deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(5);
        while (counter.count() < expected && System.nanoTime() < deadline) {
            Thread.sleep(10L);
        }
        assertEquals(expected, counter.count(), 0.0001);
    }

    private Counter counter(String name, String tagKey, String tagValue) {
        return registry.get(name).tag(tagKey, tagValue).counter();
    }
}
