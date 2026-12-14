package Univer.Parser.service;

import Univer.Parser.entity.CurrencyRate;
import Univer.Parser.repository.CurrencyRateRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDate;
import java.util.List;

@Service
public class RatePersistenceService {

    private final CurrencyRateRepository repository;

    public RatePersistenceService(CurrencyRateRepository repository) {
        this.repository = repository;
    }

    /**
     * Короткая блокирующая транзакция только вокруг записи в БД:
     * сетевой запрос и разбор XML в неё сознательно не входят.
     */
    @Transactional
    public int replaceRates(List<CurrencyRate> rates, LocalDate date) {
        repository.deleteByDate(date);
        List<CurrencyRate> saved = repository.saveAll(rates);
        repository.flush();
        return saved.size();
    }
}
