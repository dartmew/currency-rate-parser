package Univer.Parser.entity;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.Index;
import jakarta.persistence.Table;
import jakarta.persistence.UniqueConstraint;
import lombok.Data;

import java.time.LocalDate;

@Entity
@Data
@Table(
        name = "currency_rates",
        indexes = {
                @Index(name = "idx_currency_rates_date", columnList = "date"),
                @Index(name = "idx_currency_rates_rate", columnList = "rate")
        },
        uniqueConstraints = {
                @UniqueConstraint(
                        name = "uk_currency_rates_code_date",
                        columnNames = {"currency_code", "date"}
                )
        }
)
public class CurrencyRate {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "currency_name", nullable = false, length = 128)
    private String currencyName;

    @Column(name = "currency_code", nullable = false, length = 16)
    private String currencyCode;

    @Column(name = "rate", nullable = false)
    private Double rate;

    @Column(name = "daily_change", nullable = false)
    private Double dailyChange;

    @Column(name = "date", nullable = false)
    private LocalDate date;
}
