import sentry_sdk
import logging

logging.basicConfig(level=logging.DEBUG)

sentry_sdk.init(
    dsn="https://ba1f985ad5f8ffec1305433ac9fd2316@o4511906241904640.ingest.us.sentry.io/4511906243411968",
    send_default_pii=True,
    traces_sample_rate=1.0,
    debug=True,
)

try:
    1 / 0
except ZeroDivisionError:
    event_id = sentry_sdk.capture_exception()
    print(f"Captured event: {event_id}")

result = sentry_sdk.flush(timeout=10)
print(f"Flush result (True = success): {result}")
