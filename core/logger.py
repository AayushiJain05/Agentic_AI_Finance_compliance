import logging as _logging

# Configure a stdlib logger as a safe fallback
_logging.basicConfig(level=_logging.INFO)
_std_logger = _logging.getLogger("compliance-ai")

# Try to initialize Google Cloud Logging client; if it fails (missing
# credentials or library), fall back to the stdlib logger.
_gc_logger = None
try:
    from google.cloud import logging as _gcloud_logging

    try:
        _client = _gcloud_logging.Client()
        _gc_logger = _client.logger("compliance-ai")
    except Exception as _e:  # credentials or runtime error
        _std_logger.warning("Google Cloud Logging unavailable: %s", _e)
except Exception:
    _std_logger.info("google-cloud-logging library not installed; using stdlib logger")

def log_event(message: str):
    """Log `message` to Google Cloud Logging when available, otherwise
    to the standard library logger. This prevents startup failure when ADC
    (Application Default Credentials) are not present.
    """
    if _gc_logger is not None:
        try:
            _gc_logger.log_text(message)
            return
        except Exception:
            _std_logger.exception("Failed to send to Google Cloud Logging, falling back to stdlib")

    _std_logger.info(message)