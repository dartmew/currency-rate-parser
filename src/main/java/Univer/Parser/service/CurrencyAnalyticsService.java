package Univer.Parser.service;

import Univer.Parser.dto.AnalyticsResponse;
import Univer.Parser.entity.CurrencyRate;
import Univer.Parser.repository.AnalyticsSummaryProjection;
import Univer.Parser.repository.CurrencyCountProjection;
import Univer.Parser.repository.CurrencyRateRepository;
import org.springframework.data.domain.PageRequest;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

@Service
public class CurrencyAnalyticsService {

    static final double THRESHOLD = 50.0;

    private final CurrencyRateRepository repository;

    public CurrencyAnalyticsService(CurrencyRateRepository repository) {
        this.repository = repository;
    }

    /**
     * Раньше контроллер загружал все строки в heap и пять раз проходил по ним
     * parallelStream. Теперь агрегацию и top-3 считает СУБД, а в Java
     * возвращаются только несколько чисел и три строки.
     */
    @Transactional(readOnly = true)
    public AnalyticsResponse getAnalytics() {
        AnalyticsSummaryProjection summary = repository.getAnalyticsSummary();

        Map<String, Long> above50 = new LinkedHashMap<>();
        for (CurrencyCountProjection row : repository.countByCurrencyAbove(THRESHOLD)) {
            above50.put(row.getCurrencyCode(), row.getTotal());
        }

        List<CurrencyRate> top3 = repository.findTopRates(PageRequest.of(0, 3));

        return new AnalyticsResponse(
                value(summary == null ? null : summary.getTotalRecords()),
                value(summary == null ? null : summary.getUniqueCurrencies()),
                above50,
                summary == null || summary.getSumOfRates() == null ? 0.0 : summary.getSumOfRates(),
                summary == null || summary.getAverageRate() == null ? 0.0 : summary.getAverageRate(),
                top3
        );
    }

    private static long value(Long number) {
        return number == null ? 0L : number;
    }
}
