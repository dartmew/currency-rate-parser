package Univer.Parser.service;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;
import org.springframework.web.reactive.function.client.WebClient;

import java.time.Duration;

/**
 * Адаптер к внешнему источнику. Сетевой вызов ограничен таймаутом,
 * чтобы зависший сайт не удерживал поток и не раздувал очередь.
 */
@Component
public class CbrRateSource {

    private final WebClient webClient;

    public CbrRateSource(WebClient.Builder webClientBuilder,
                         @Value("${app.cbr.base-url:https://www.cbr-xml-daily.ru}") String baseUrl) {
        this.webClient = webClientBuilder.baseUrl(baseUrl).build();
    }

    public String fetchXml() {
        String xml = webClient.get()
                .uri("/daily_utf8.xml")
                .retrieve()
                .bodyToMono(String.class)
                .timeout(Duration.ofSeconds(10))
                .block(Duration.ofSeconds(15));

        if (xml == null || xml.isBlank()) {
            throw new IllegalStateException("Источник вернул пустой XML");
        }
        return xml;
    }
}
