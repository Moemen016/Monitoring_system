from flask import Flask
from prometheus_client import Counter, generate_latest
from prometheus_client import CONTENT_TYPE_LATEST
import logging

app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)

REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests"
)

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
