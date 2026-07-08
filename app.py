import logging
logging.basicConfig(level=logging.DEBUG)  # MUST be the first basicConfig call

from flask import Flask
from prometheus_client import Counter, generate_latest
from prometheus_client import CONTENT_TYPE_LATEST
from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.flask import FlaskInstrumentor

app = Flask(__name__)

resource = Resource.create({
    "service.name": "flask-app"
})

trace.set_tracer_provider(
    TracerProvider(resource=resource)
)
tracer_provider = trace.get_tracer_provider()

# --- FIXED EXPORTER BLOCK ---
otlp_exporter = OTLPSpanExporter(
    endpoint="127.0.0.1:4317",
    insecure=True
)

tracer_provider.add_span_processor(
    BatchSpanProcessor(otlp_exporter)
)

FlaskInstrumentor().instrument_app(app)

for handler in logging.root.handlers:
    handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
logging.root.addHandler(logging.FileHandler("app.log"))

REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests"
)

@app.route("/trace")
def trace_test():
    tracer = trace.get_tracer(__name__)
    with tracer.start_as_current_span("manual-test-span"):
        pass
    result = tracer_provider.force_flush()
    logging.info(f"force_flush result: {result}")
    return "trace generated"

@app.route("/")
def home():
    REQUEST_COUNT.inc()
    logging.info("Home endpoint called")
    return "Hello Observability!"

@app.route("/metrics")
def metrics():
    logging.info("Metrics endpoint scraped")
    return generate_latest(), 200, {
        "Content-Type": CONTENT_TYPE_LATEST
    }

if __name__ == "__main__":
    logging.info("Flask application started")
    app.run(host="0.0.0.0", port=8000)
