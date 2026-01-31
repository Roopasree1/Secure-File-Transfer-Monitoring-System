import os
import time
import psutil

from utils import load_policy, is_sensitive, is_restricted_extension
from logger import log_alert, log_event
from bulk_detector import record_transfer, is_bulk_transfer

policy = load_policy()

def detect_violation(file_path):
    user = psutil.Process().username()
    timestamp = time.time()

    record_transfer(user, timestamp)

    if is_sensitive(file_path, policy):
        log_alert(f"Sensitive file accessed: {file_path}")

    if is_restricted_extension(file_path, policy):
        log_event(f"Restricted file type detected: {file_path}")

    if is_bulk_transfer(
        user,
        policy["monitoring_rules"]["bulk_transfer_threshold"],
        policy["monitoring_rules"]["bulk_time_window_seconds"]
    ):
        log_alert(f"Bulk transfer detected by {user}")
