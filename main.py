from flask import Flask, request, jsonify

import sentry_sdk

sentry_sdk.init(
    dsn="https://ba1f985ad5f8ffec1305433ac9fd2316@o4511906241904640.ingest.us.sentry.io/4511906243411968",
    # Add data like request headers and IP for users,
    # see https://docs.sentry.io/platforms/python/data-management/data-collected/ for more info
    send_default_pii=True,
    # Enable sending logs to Sentry
    enable_logs=True,
    # Set traces_sample_rate to 1.0 to capture 100%
    # of transactions for tracing.
    traces_sample_rate=1.0,
    # Set profile_session_sample_rate to 1.0 to profile 100%
    # of profile sessions.
    profile_session_sample_rate=1.0,
    # Set profile_lifecycle to "trace" to automatically
    # run the profiler on when there is an active transaction
    profile_lifecycle="trace",
)

app = Flask(__name__)


@app.route("/")
def root():
    return jsonify({"message": "Hello World"})


@app.route("/divide")
def divide():
    result = 1 / 0
    return jsonify({"result": result})


@app.route("/users/<int:user_id>")
def get_user(user_id):
    users = {1: "Alice", 2: "Bob"}
    return jsonify({"name": users[user_id]})


@app.route("/parse")
def parse_input():
    value = request.args.get("value", "not-a-number")
    parsed = int(value)
    return jsonify({"parsed": parsed})
