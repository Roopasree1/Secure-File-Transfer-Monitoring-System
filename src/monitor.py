from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

from detector import detect_violation
from logger import log_event

WATCH_PATH = "test_files"

class FileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            log_event(f"File created: {event.src_path}")
            detect_violation(event.src_path)

    def on_modified(self, event):
        if not event.is_directory:
            log_event(f"File modified: {event.src_path}")
            detect_violation(event.src_path)

    def on_deleted(self, event):
        log_event(f"File deleted: {event.src_path}")

if __name__ == "__main__":
    observer = Observer()
    observer.schedule(FileHandler(), WATCH_PATH, recursive=True)
    observer.start()

    print("[+] Secure File Transfer Monitoring Started")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
