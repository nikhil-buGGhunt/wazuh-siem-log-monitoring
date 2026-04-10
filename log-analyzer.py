import re

log_file = "sample-logs.log"

failed_logins = 0

with open(log_file, "r") as file:
    for line in file:
        if "Failed login attempt" in line:
            failed_logins += 1
        if "ALERT" in line:
            print("[!] ALERT DETECTED:", line.strip())

print("\nTotal Failed Login Attempts:", failed_logins)

if failed_logins >= 3:
    print("[!] Possible Brute Force Attack Detected!")