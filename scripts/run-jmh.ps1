param(
    [int]$WarmupIterations = 3,
    [int]$MeasurementIterations = 10,
    [string]$OutputFile = "target/jmh-result.json"
)

$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location $projectRoot

& .\mvnw.cmd -q test-compile
if ($LASTEXITCODE -ne 0) { throw "test-compile failed" }

& .\mvnw.cmd -q "-DincludeScope=test" "-Dmdep.outputFile=target/test-classpath.txt" dependency:build-classpath
if ($LASTEXITCODE -ne 0) { throw "dependency:build-classpath failed" }

$allEntries = (Get-Content "target/test-classpath.txt" -Raw).Trim() -split ";"
$wantedEntries = $allEntries | Where-Object {
    $_ -match "(jmh-core|jmh-generator|jopt-simple|commons-math3|jsoup-|spring-context-|spring-beans-|spring-core-|jakarta.persistence-api|jakarta.annotation-api|slf4j-api|micrometer-observation-1)"
}

$classpath = "target/test-classes;target/classes;" + ($wantedEntries -join ";")

& java -cp $classpath org.openjdk.jmh.Main `
    "Univer.Parser.benchmark.CurrencyParsingBenchmark" `
    -wi $WarmupIterations -i $MeasurementIterations -f 1 -w 1s -r 1s `
    -prof gc -rf json -rff $OutputFile

if ($LASTEXITCODE -ne 0) { throw "JMH run failed" }
Write-Host "JMH result: $projectRoot\$OutputFile"
