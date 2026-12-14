package Univer.Parser.service;

import Univer.Parser.entity.CurrencyRate;
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;
import org.jsoup.select.Elements;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;

import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.stream.Collectors;

/**
 * Чистый разбор XML ЦБ РФ. Класс не зависит от HTTP, БД и Spring-контекста,
 * поэтому одним и тем же кодом пользуются приложение и JMH-бенчмарк.
 */
@Component
public class CurrencyXmlParser {

    public enum Strategy {
        FOR_LOOP,
        STREAM,
        PARALLEL_STREAM
    }

    public record ParseResult(List<CurrencyRate> rates, int rejected) {
    }

    private final Strategy strategy;

    public CurrencyXmlParser(@Value("${app.parser.strategy:FOR_LOOP}") Strategy strategy) {
        this.strategy = strategy;
    }

    public ParseResult parse(String xml, LocalDate date) {
        Document document = Jsoup.parse(xml, "", org.jsoup.parser.Parser.xmlParser());
        return parse(document.select("Valute"), date);
    }

    public ParseResult parse(Elements valutes, LocalDate date) {
        List<CurrencyRate> rates = switch (strategy) {
            case FOR_LOOP -> mapWithForLoop(valutes, date);
            case STREAM -> mapWithStream(valutes, date, false);
            case PARALLEL_STREAM -> mapWithStream(valutes, date, true);
        };
        return new ParseResult(rates, valutes.size() - rates.size());
    }

    private List<CurrencyRate> mapWithForLoop(Elements valutes, LocalDate date) {
        List<CurrencyRate> rates = new ArrayList<>(valutes.size());
        for (Element valute : valutes) {
            CurrencyRate rate = mapToCurrencyRate(valute, date);
            if (rate != null) {
                rates.add(rate);
            }
        }
        return rates;
    }

    private List<CurrencyRate> mapWithStream(Elements valutes, LocalDate date, boolean parallel) {
        var stream = parallel ? valutes.parallelStream() : valutes.stream();
        return stream
                .map(valute -> mapToCurrencyRate(valute, date))
                .filter(Objects::nonNull)
                .collect(Collectors.toCollection(() -> new ArrayList<>(valutes.size())));
    }

    public static CurrencyRate mapToCurrencyRate(Element valute, LocalDate date) {
        try {
            CurrencyRate rate = new CurrencyRate();
            rate.setCurrencyCode(valute.select("CharCode").text());
            rate.setCurrencyName(valute.select("Name").text());
            rate.setRate(Double.parseDouble(valute.select("Value").text().replace(",", ".")));
            rate.setDate(date);
            rate.setDailyChange(0.0);
            return rate;
        } catch (RuntimeException e) {
            return null;
        }
    }
}
