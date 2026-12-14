package Univer.Parser.repository;

/**
 * Проекция агрегатов, которые считает сама СУБД.
 * В Java приходит одна строка вместо миллионов сущностей.
 */
public interface AnalyticsSummaryProjection {
    Long getTotalRecords();

    Long getUniqueCurrencies();

    Double getSumOfRates();

    Double getAverageRate();
}
