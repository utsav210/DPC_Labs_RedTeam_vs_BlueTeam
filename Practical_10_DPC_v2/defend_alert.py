import time
import re
import os
from collections import defaultdict, deque

LOG_FILE = "access.log"
ALERT_FILE = "alerts.log"

# Detection Thresholds
BRUTE_FORCE_THRESHOLD = 5
SCAN_THRESHOLD = 5
TIME_WINDOW = 10  # seconds

# State tracking
# ip_tracker = { 'IP': { 'login_fails': deque([timestamps]), 'scan_fails': deque([timestamps]) } }
ip_tracker = defaultdict(lambda: {'login_fails': deque(), 'scan_fails': deque()})

def log_alert(message):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    alert_msg = f"[{timestamp}] ALERT: {message}"
    print(alert_msg)
    with open(ALERT_FILE, "a") as f:
        f.write(alert_msg + "\n")

def parse_log_line(line):
    # Format: 127.0.0.1 - POST /login 401
    # Regex to extract IP, Method, Path, Status
    # Note: The log format in server.py is: f"{request.remote_addr} - {request.method} {request.path} {response.status_code}"
    # Example: 127.0.0.1 - POST /login 401
    
    match = re.match(r"(\d+\.\d+\.\d+\.\d+) - (\w+) (\S+) (\d+)", line)
    if match:
        return match.groups()
    return None

def clean_old_events(events_deque):
    current_time = time.time()
    while events_deque and current_time - events_deque[0] > TIME_WINDOW:
        events_deque.popleft()

def monitor_logs():
    print(f"[*] Monitoring {LOG_FILE} for threats...")
    
    # Open file and seek to end
    try:
        f = open(LOG_FILE, "r")
        f.seek(0, os.SEEK_END)
    except FileNotFoundError:
        print(f"[!] {LOG_FILE} not found. Waiting for it to be created...")
        while not os.path.exists(LOG_FILE):
            time.sleep(1)
        f = open(LOG_FILE, "r")
        f.seek(0, os.SEEK_END)

    while True:
        line = f.readline()
        if not line:
            time.sleep(0.1)
            continue
        
        line = line.strip()
        if not line:
            continue

        parsed = parse_log_line(line)
        if parsed:
            ip, method, path, status = parsed
            status = int(status)
            current_time = time.time()

            # Brute Force Detection (401 on /login)
            if status == 401 and path == "/login":
                ip_tracker[ip]['login_fails'].append(current_time)
                clean_old_events(ip_tracker[ip]['login_fails'])
                
                if len(ip_tracker[ip]['login_fails']) >= BRUTE_FORCE_THRESHOLD:
                    log_alert(f"Potential Brute Force Attack detected from {ip} (Multiple 401s on /login)")
                    # Clear to avoid spamming alerts for the same burst
                    ip_tracker[ip]['login_fails'].clear()

            # Directory Scanning Detection (404 or 403)
            if status in [404, 403]:
                ip_tracker[ip]['scan_fails'].append(current_time)
                clean_old_events(ip_tracker[ip]['scan_fails'])

                if len(ip_tracker[ip]['scan_fails']) >= SCAN_THRESHOLD:
                    log_alert(f"Potential Directory Scanning detected from {ip} (Multiple 403/404s)")
                    ip_tracker[ip]['scan_fails'].clear()

if __name__ == "__main__":
    monitor_logs()
