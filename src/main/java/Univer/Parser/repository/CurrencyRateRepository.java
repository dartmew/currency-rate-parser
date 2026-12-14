package Univer.Parser.repository;

import Univer.Parser.entity.CurrencyRate;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.time.LocalDate;
import java.util.List;

public interface CurrencyRateRepository extends JpaRepository<CurrencyRate, Long>,
        JpaSpecificationExecutor<CurrencyRate> {

    List<CurrencyRate> findByCurrencyCodeAndDate(String currencyCode, LocalDate date);

    /**
     * Одна агрегирующая SQL-выборка вместо загрузки всех строк в heap.
     */
    @Query("""
            select count(r) as totalRecords,
                   count(distinct r.currencyCode) as uniqueCurrencies,
                   coalesce(sum(r.rate), 0.0) as sumOfRates,
                   coalesce(avg(r.rate), 0.0) as averageRate
            from CurrencyRate r
            """)
    AnalyticsSummaryProjection getAnalyticsSummary();

    @Query("""
            select r.currencyCode as currencyCode, count(r) as total
            from CurrencyRate r
            where r.rate > :threshold
            group by r.currencyCode
            order by r.currencyCode
            """)
    List<CurrencyCountProjection> countByCurrencyAbove(@Param("threshold") double threshold);

    @Query("""
            select r
            from CurrencyRate r
            where r.rate is not null
            order by r.rate desc
            """)
    List<CurrencyRate> findTopRates(Pageable pageable);

    /**
     * Массовое удаление одной командой. Старый вариант findByDate + deleteAll
     * выполнял SELECT и затем отдельный DELETE на каждую строку (N+1 на записи).
     */
    @Modifying(flushAutomatically = true, clearAutomatically = true)
    @Query("delete from CurrencyRate r where r.date = :date")
    int deleteByDate(@Param("date") LocalDate date);
}
