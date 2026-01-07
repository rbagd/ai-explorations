# OpenTelemetry Collector Smart Meter POC Notes

## Goal
Create a POC where OpenTelemetry Collector reads data from a serial device (Belgian smart meter) and maps OBIS codes.

## Research Findings
- **OTEL Receiver**: No native DSMR receiver exists. Best approach is a "bridge" script (Python) that reads serial data and pushes to OTEL Collector via OTLP.
- **OBIS Codes**: Belgian smart meters (Fluvius/Sibelga) use standard OBIS codes (e.g., 1.8.1 for Day Consumption).
- **Architecture**:
    1. `mock_smart_meter.py`: Simulates the P1 port output.
    2. `dsmr_reader.py`: Reads the P1 stream, parses it, maps OBIS codes, and exports to OTEL.
    3. `otel-config.yaml`: Configures the collector to receive OTLP and log to file.

## Detailed Plan
1.  **Environment Setup**: Install necessary Python libraries (`opentelemetry-distro`, `opentelemetry-exporter-otlp`).
2.  **Mock Data**: Create a sample DSMR telegram file based on Belgian standards.
3.  **Mock Device**: Create `mock_smart_meter.py` that outputs these telegrams to a PTY (Pseudo-Terminal) to simulate a serial port.
4.  **Reader & Mapper**: Create `dsmr_reader.py`.
    - Connect to the PTY.
    - Parse the telegram (extract OBIS codes and values).
    - Map OBIS codes to meaningful metric names (e.g., `1.8.1` -> `electricity.consumption.day`).
    - Create OTEL Metrics and export them.
5.  **Collector Config**: Create `otel-config.yaml` to listen on OTLP (4317/4318) and export to `file`.
6.  **Run & Verify**: Run the mock, the reader, and the collector (or just verify the reader's output if collector binary isn't available/runnable).
    - *Self-correction*: The environment might not have the `otelcol` binary. I should check. If not, I can just verify the `dsmr_reader.py` sends data to a mock OTLP receiver or just print to console for the POC, but the request specifically mentioned "opentelemetry collector is reading data". If I can't run the actual collector, I will simulate the architecture and rely on the Python SDK's OTLP exporter.
    - I will check if I can download/run the collector.

## OBIS Code Mapping (Belgian Market)
| OBIS Code | Description | Metric Name | Unit |
|---|---|---|---|
| 1.8.1 | Consumption Day | electricity.consumption.tariff1 | kWh |
| 1.8.2 | Consumption Night | electricity.consumption.tariff2 | kWh |
| 2.8.1 | Injection Day | electricity.injection.tariff1 | kWh |
| 2.8.2 | Injection Night | electricity.injection.tariff2 | kWh |
| 1.7.0 | Current Power Consumption | electricity.power.consumption | kW |
| 2.7.0 | Current Power Injection | electricity.power.injection | kW |
| 32.7.0 | Voltage L1 | electricity.voltage.l1 | V |
| 52.7.0 | Voltage L2 | electricity.voltage.l2 | V |
| 72.7.0 | Voltage L3 | electricity.voltage.l3 | V |
