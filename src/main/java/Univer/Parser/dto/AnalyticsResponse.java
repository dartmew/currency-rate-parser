package Univer.Parser.dto;

import Univer.Parser.entity.CurrencyRate;

import java.util.List;
import java.util.Map;

public record AnalyticsResponse(
        long totalRecords,
        long uniqueCurrencies,
        Map<String, Long> currenciesAbove50,
        double sumOfRates,
        double averageRate,
        List<CurrencyRate> top3
) {
}
