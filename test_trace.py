from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
import time

trace.set_tracer_provider(TracerProvider())

span_exporter = OTLPSpanExporter(
    endpoint="localhost:4317",
    insecure=True
)

trace.get_tracer_provider().add_span_processor(
    BatchSpanProcessor(span_exporter)
)

tracer = trace.get_tracer("test")

with tracer.start_as_current_span("hello-span"):
    print("span created")

time.sleep(5)

