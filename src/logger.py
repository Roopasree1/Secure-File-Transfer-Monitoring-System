import logging
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")

os.makedirs(LOG_DIR, exist_ok=True)

activity_log = os.path.join(LOG_DIR, "file_activity.log")
alert_log = os.path.join(LOG_DIR, "alerts.log")

logger = logging.getLogger("SFTMS")
logger.setLevel(logging.INFO)

if not logger.handlers:
    activity_handler = logging.FileHandler(activity_log)
    alert_handler = logging.FileHandler(alert_log)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    activity_handler.setFormatter(formatter)
    alert_handler.setFormatter(formatter)

    logger.addHandler(activity_handler)
    logger.addHandler(alert_handler)

def log_event(msg):
    logger.info(msg)

def log_alert(msg):
    logger.warning("ALERT: " + msg)

