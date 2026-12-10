import random
import time
from prometheus_client import Counter, Gauge, Histogram, start_http_server

EVENTS = Counter("lab_events_total", "Total generated events")
TEMPERATURE = Gauge("lab_temperature_celsius", "Simulated temperature in Celsius")
LOAD = Gauge("lab_load_percent", "Simulated load in percent")
DURATION = Histogram("lab_operation_duration_seconds", "Operation duration in seconds",
                     buckets=(0.01, 0.025, 0.05, 0.1, 0.2, 0.3, 0.5))


def main():
    start_http_server(8000)
    temperature = 22.0
    while True:
        started = time.monotonic()
        time.sleep(random.uniform(0.01, 0.3))
        DURATION.observe(time.monotonic() - started)
        EVENTS.inc()
        temperature = max(18.0, min(30.0, temperature + random.uniform(-0.5, 0.5)))
        TEMPERATURE.set(temperature)
        LOAD.set(random.uniform(40.0, 99.0))
        time.sleep(1)


if __name__ == "__main__":
    main()
