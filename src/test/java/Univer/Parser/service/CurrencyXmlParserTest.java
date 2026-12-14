package Univer.Parser.service;

import Univer.Parser.entity.CurrencyRate;
import org.jsoup.Jsoup;
import org.jsoup.nodes.Element;
import org.jsoup.parser.Parser;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.EnumSource;

import java.time.LocalDate;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;

class CurrencyXmlParserTest {

    private static final LocalDate DATE = LocalDate.of(2026, 12, 14);

    private static final String XML = """
            <ValCurs Date="14.12.2026" name="Foreign Currency Market">
              <Valute ID="R01235">
                <NumCode>840</NumCode>
                <CharCode>USD</CharCode>
                <Nominal>1</Nominal>
                <Name>Доллар США</Name>
                <Value>80,9734</Value>
              </Valute>
              <Valute ID="R01239">
                <NumCode>978</NumCode>
                <CharCode>EUR</CharCode>
                <Nominal>1</Nominal>
                <Name>Евро</Name>
                <Value>95,1234</Value>
              </Valute>
            </ValCurs>
            """;

    private Element parseValute(String innerXml) {
        String xml = "<Valute>" + innerXml + "</Valute>";
        return Jsoup.parse(xml, "", Parser.xmlParser()).selectFirst("Valute");
    }

    @Test
    void mapToCurrencyRate_parsesValidValute() {
        Element valute = parseValute(
                "<CharCode>USD</CharCode>" +
                        "<Name>Доллар США</Name>" +
                        "<Value>80,9734</Value>");

        CurrencyRate rate = CurrencyXmlParser.mapToCurrencyRate(valute, DATE);

        assertNotNull(rate);
        assertEquals("USD", rate.getCurrencyCode());
        assertEquals("Доллар США", rate.getCurrencyName());
        assertEquals(80.9734, rate.getRate(), 0.0001);
        assertEquals(DATE, rate.getDate());
    }

    @Test
    void mapToCurrencyRate_returnsNullOnInvalidValue() {
        Element valute = parseValute(
                "<CharCode>BAD</CharCode>" +
                        "<Name>Некорректная валюта</Name>" +
                        "<Value>not-a-number</Value>");

        CurrencyRate rate = CurrencyXmlParser.mapToCurrencyRate(valute, DATE);

        assertNull(rate, "При невалидном Value метод должен вернуть null, а не бросить исключение");
    }

    @ParameterizedTest
    @EnumSource(CurrencyXmlParser.Strategy.class)
    void everyStrategyParsesSameRates(CurrencyXmlParser.Strategy strategy) {
        CurrencyXmlParser parser = new CurrencyXmlParser(strategy);

        CurrencyXmlParser.ParseResult result = parser.parse(XML, DATE);

        assertEquals(2, result.rates().size());
        assertEquals(0, result.rejected());
        assertEquals("USD", result.rates().get(0).getCurrencyCode());
        assertEquals("EUR", result.rates().get(1).getCurrencyCode());
    }

    @ParameterizedTest
    @EnumSource(CurrencyXmlParser.Strategy.class)
    void invalidValuteIsCountedAsRejected(CurrencyXmlParser.Strategy strategy) {
        String xml = """
                <ValCurs>
                  <Valute>
                    <CharCode>USD</CharCode>
                    <Name>Доллар США</Name>
                    <Value>80,9734</Value>
                  </Valute>
                  <Valute>
                    <CharCode>BAD</CharCode>
                    <Name>Сломанная валюта</Name>
                    <Value>not-a-number</Value>
                  </Valute>
                </ValCurs>
                """;

        CurrencyXmlParser.ParseResult result = new CurrencyXmlParser(strategy).parse(xml, DATE);

        assertEquals(1, result.rates().size());
        assertEquals(1, result.rejected());
    }
}
