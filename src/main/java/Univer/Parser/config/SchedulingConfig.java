package Univer.Parser.config;

import Univer.Parser.service.CurrencyParsingService;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.context.annotation.Configuration;
import org.springframework.scheduling.annotation.EnableScheduling;
import org.springframework.scheduling.annotation.Scheduled;

@Configuration
@EnableScheduling
@ConditionalOnProperty(name = "app.scheduling.enabled", havingValue = "true", matchIfMissing = true)
public class SchedulingConfig {

    private final CurrencyParsingService parsingService;

    public SchedulingConfig(CurrencyParsingService parsingService) {
        this.parsingService = parsingService;
    }

    @Scheduled(
            initialDelayString = "${app.scheduling.initial-delay-ms:60000}",
            fixedDelayString = "${app.scheduling.fixed-delay-ms:3600000}"
    )
    public void scheduleFetch() {
        parsingService.fetchAndSaveRates();
    }
}
