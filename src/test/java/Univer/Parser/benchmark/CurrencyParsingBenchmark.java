package Univer.Parser.benchmark;

import Univer.Parser.entity.CurrencyRate;
import Univer.Parser.service.CurrencyXmlParser;
import org.openjdk.jmh.annotations.Benchmark;
import org.openjdk.jmh.annotations.BenchmarkMode;
import org.openjdk.jmh.annotations.Fork;
import org.openjdk.jmh.annotations.Measurement;
import org.openjdk.jmh.annotations.Mode;
import org.openjdk.jmh.annotations.OutputTimeUnit;
import org.openjdk.jmh.annotations.Param;
import org.openjdk.jmh.annotations.Scope;
import org.openjdk.jmh.annotations.Setup;
import org.openjdk.jmh.annotations.State;
import org.openjdk.jmh.annotations.Threads;
import org.openjdk.jmh.annotations.Warmup;

import java.time.LocalDate;
import java.util.List;
import java.util.Locale;
import java.util.concurrent.TimeUnit;

/**
 * JMH сравнивает полный разбор XML (Jsoup + маппинг) для трёх реализаций.
 * Запуск: см. README, раздел JMH.
 */
@BenchmarkMode(Mode.AverageTime)
@OutputTimeUnit(TimeUnit.MICROSECONDS)
@Warmup(iterations = 3, time = 1)
@Measurement(iterations = 5, time = 1)
@Fork(1)
@Threads(1)
public class CurrencyParsingBenchmark {

    private static final LocalDate DATE = LocalDate.of(2026, 12, 14);

    @Benchmark
    public List<CurrencyRate> parseForLoop(BenchmarkState state) {
        return state.forLoop.parse(state.xml, DATE).rates();
    }

    @Benchmark
    public List<CurrencyRate> parseStream(BenchmarkState state) {
        return state.stream.parse(state.xml, DATE).rates();
    }

    @Benchmark
    public List<CurrencyRate> parseParallelStream(BenchmarkState state) {
        return state.parallelStream.parse(state.xml, DATE).rates();
    }

    @State(Scope.Benchmark)
    public static class BenchmarkState {

        @Param({"50", "1000"})
        public int valutes;

        private String xml;
        private CurrencyXmlParser forLoop;
        private CurrencyXmlParser stream;
        private CurrencyXmlParser parallelStream;

        @Setup
        public void setUp() {
            this.xml = buildXml(valutes);
            this.forLoop = new CurrencyXmlParser(CurrencyXmlParser.Strategy.FOR_LOOP);
            this.stream = new CurrencyXmlParser(CurrencyXmlParser.Strategy.STREAM);
            this.parallelStream = new CurrencyXmlParser(CurrencyXmlParser.Strategy.PARALLEL_STREAM);
        }
    }

    private static String buildXml(int count) {
        StringBuilder xml = new StringBuilder(256 + count * 200);
        xml.append("<ValCurs Date=\"14.12.2026\" name=\"Benchmark\">");
        for (int i = 0; i < count; i++) {
            xml.append("<Valute ID=\"R").append(i).append("\">")
                    .append("<CharCode>C").append(String.format(Locale.ROOT, "%03d", i % 1000)).append("</CharCode>")
                    .append("<Name>Benchmark currency ").append(i).append("</Name>")
                    .append("<Value>")
                    .append(String.format(Locale.ROOT, "%.4f", 20.0 + (i % 80) * 0.73))
                    .append("</Value>")
                    .append("</Valute>");
        }
        return xml.append("</ValCurs>").toString();
    }
}
