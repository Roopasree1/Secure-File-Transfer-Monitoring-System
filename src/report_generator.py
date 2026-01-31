import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

activity_log = os.path.join(LOG_DIR, "file_activity.log")
alert_log = os.path.join(LOG_DIR, "alerts.log")
report_file = os.path.join(REPORT_DIR, "final_audit_report.txt")

os.makedirs(REPORT_DIR, exist_ok=True)

def generate_report():
    with open(report_file, "w") as report:
        report.write("SECURE FILE TRANSFER MONITORING SYSTEM\n")
        report.write("FINAL AUDIT REPORT\n")
        report.write("=" * 50 + "\n\n")

        report.write("FILE ACTIVITY LOGS\n")
        report.write("-" * 30 + "\n")
        if os.path.exists(activity_log):
            with open(activity_log) as f:
                report.write(f.read())
        else:
            report.write("No file activity logs found.\n")

        report.write("\n\nSECURITY ALERTS\n")
        report.write("-" * 30 + "\n")
        if os.path.exists(alert_log):
            with open(alert_log) as f:
                report.write(f.read())
        else:
            report.write("No alert logs found.\n")

    print("[+] Final audit report generated successfully")

if __name__ == "__main__":
    generate_report()

