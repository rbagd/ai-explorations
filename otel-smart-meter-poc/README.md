# OpenTelemetry Collector Smart Meter POC

This Proof of Concept (POC) demonstrates how to read data from a Belgian Smart Meter (DSMR 5.0), map OBIS codes to OpenTelemetry metrics, and send them to an OpenTelemetry Collector.

## Architecture

1.  **Mock Smart Meter (`mock_smart_meter.py`)**: Simulates a smart meter connected via a serial port. It generates DSMR 5.0 telegrams and writes them to a pseudo-terminal (PTY).
2.  **DSMR Reader (`dsmr_reader.py`)**: A Python script that:
    -   Reads from the serial port (PTY).
    -   Parses the DSMR telegrams.
    -   Maps OBIS codes to meaningful metric names.
    -   Exports metrics to the OpenTelemetry Collector via OTLP (gRPC/HTTP).
3.  **OpenTelemetry Collector (`otel-config.yaml`)**: Configured to receive OTLP metrics and export them to a file (`otel_output.json`) for verification.

## Prerequisites

-   Python 3
-   `opentelemetry-distro`, `opentelemetry-exporter-otlp`, `pyserial`
-   OpenTelemetry Collector binary (`otelcol`)

## How to Run

1.  **Install Dependencies**:
    ```bash
    pip install opentelemetry-api opentelemetry-sdk opentelemetry-exporter-otlp pyserial
    ```

2.  **Start the Collector**:
    ```bash
    ./otelcol --config otel-config.yaml > collector.log 2>&1 &
    ```

3.  **Start the Mock Smart Meter**:
    ```bash
    python3 mock_smart_meter.py
    ```
    *Note the PTY device it outputs (e.g., `/dev/pts/1`).*

4.  **Start the Reader**:
    ```bash
    python3 dsmr_reader.py /dev/pts/1
    ```
    *(Replace `/dev/pts/1` with the actual PTY from the previous step).*

5.  **Verify**:
    Check `otel_output.json`. You should see metrics like `electricity.consumption.tariff1` with values parsed from the mock telegram.

## OBIS Code Mapping

| OBIS Code | Metric Name | Description |
|---|---|---|
| 1-0:1.8.1 | electricity.consumption.tariff1 | Total consumption day rate (kWh) |
| 1-0:1.8.2 | electricity.consumption.tariff2 | Total consumption night rate (kWh) |
| 1-0:2.8.1 | electricity.injection.tariff1 | Total injection day rate (kWh) |
| 1-0:2.8.2 | electricity.injection.tariff2 | Total injection night rate (kWh) |
| 1-0:1.7.0 | electricity.power.consumption | Current power consumption (kW) |
| 1-0:2.7.0 | electricity.power.injection | Current power injection (kW) |
| 1-0:32.7.0 | electricity.voltage.l1 | Voltage Phase 1 (V) |
| 1-0:52.7.0 | electricity.voltage.l2 | Voltage Phase 2 (V) |
| 1-0:72.7.0 | electricity.voltage.l3 | Voltage Phase 3 (V) |
