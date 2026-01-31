import time
from collections import defaultdict

transfer_log = defaultdict(list)

def record_transfer(user, timestamp):
    transfer_log[user].append(timestamp)

def is_bulk_transfer(user, threshold, window):
    now = time.time()
    recent = [t for t in transfer_log[user] if now - t <= window]
    transfer_log[user] = recent
    return len(recent) >= threshold
