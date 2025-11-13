from flask import Flask, jsonify
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

REQUEST_COUNT = Counter("app_request_count","Total HTTP requests",["method","endpoint"])

@app.before_request
def before_request():
    from flask import request
    REQUEST_COUNT.labels(method=request.method, endpoint=request.path).inc()

@app.route("/")
def index():
    return jsonify(message="Welcome to the DevOps demo app", status="ok")

@app.route("/health")
def health():
    return jsonify(status="healthy")

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
