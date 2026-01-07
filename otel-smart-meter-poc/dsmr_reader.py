import re
import serial
import time
import sys
import logging
from opentelemetry import metrics
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.exporter.otlp.proto.grpc.metric_exporter import OTLPMetricExporter
from opentelemetry.sdk.resources import Resource

# Configuration
SERIAL_PORT = sys.argv[1] if len(sys.argv) > 1 else "/dev/ttyUSB0"
BAUD_RATE = 115200
OTLP_ENDPOINT = "http://localhost:4317"

# OBIS Code Mapping (Belgian/DSMR 5.0)
OBIS_MAP = {
    "1-0:1.8.1": ("electricity.consumption.tariff1", "kWh"),
    "1-0:1.8.2": ("electricity.consumption.tariff2", "kWh"),
    "1-0:2.8.1": ("electricity.injection.tariff1", "kWh"),
    "1-0:2.8.2": ("electricity.injection.tariff2", "kWh"),
    "1-0:1.7.0": ("electricity.power.consumption", "kW"),
    "1-0:2.7.0": ("electricity.power.injection", "kW"),
    "1-0:32.7.0": ("electricity.voltage.l1", "V"),
    "1-0:52.7.0": ("electricity.voltage.l2", "V"),
    "1-0:72.7.0": ("electricity.voltage.l3", "V"),
    # Add more as needed
}

def setup_otel():
    resource = Resource(attributes={
        "service.name": "smart-meter-reader",
        "service.version": "0.1.0"
    })

    exporter = OTLPMetricExporter(endpoint=OTLP_ENDPOINT, insecure=True)
    reader = PeriodicExportingMetricReader(exporter, export_interval_millis=5000)
    provider = MeterProvider(resource=resource, metric_readers=[reader])
    metrics.set_meter_provider(provider)
    return metrics.get_meter("smart-meter-reader")

def parse_line(line):
    # Example line: 1-0:1.8.1(000123.456*kWh)
    # Regex to extract OBIS code and value
    match = re.search(r'(\d+-\d+:\d+\.\d+\.\d+)\(([\d\.]+)\*(\w+)\)', line)
    if match:
        obis = match.group(1)
        value = float(match.group(2))
        unit = match.group(3)
        return obis, value, unit
    return None, None, None

def main():
    meter = setup_otel()
    instruments = {}

    # Initialize instruments
    for obis, (name, unit) in OBIS_MAP.items():
        instruments[obis] = meter.create_gauge(
            name=name,
            unit=unit,
            description=f"Smart meter metric for OBIS {obis}"
        )

    print(f"Connecting to {SERIAL_PORT}...")
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=10)
        print("Connected.")

        buffer = ""
        while True:
            # Read line by line
            line = ser.readline().decode('ascii', errors='ignore').strip()

            # Simple check for telegram start/end
            if line.startswith('/'):
                print("Start of telegram")
            elif line.startswith('!'):
                print("End of telegram")

            obis, value, unit = parse_line(line)
            if obis and obis in OBIS_MAP:
                # print(f"Parsed: {obis} -> {value} {unit}")
                # Record metric
                instruments[obis].set(value)

    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'ser' in locals() and ser.is_open:
            ser.close()

if __name__ == "__main__":
    main()
