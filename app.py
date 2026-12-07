from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()


def _truthy(v):
    return str(v).strip().lower() not in ("false", "0", "no", "off")


@app.get("/jobs")
def jobs():
    fresher_only = _truthy(request.args.get("fresher_only", "true"))
    results = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"), fresher_only=fresher_only)
    return jsonify(count=len(results), jobs=results)

@app.get("/")
def index():
    return jsonify(message="Job feed API", try_url="/jobs?city=Pune&q=analyst")


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(debug=True)
