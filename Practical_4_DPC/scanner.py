import socket
import threading
import argparse
import time
from queue import Queue

# Threading lock for clean output
print_lock = threading.Lock()

def port_scan(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        conn = s.connect_ex((target, port))
        if conn == 0:
            with print_lock:
                print(f"Port {port} is OPEN")
        s.close()
    except:
        pass

def threader(target, q):
    while True:
        worker = q.get()
        port_scan(target, worker)
        q.task_done()

def main():
    parser = argparse.ArgumentParser(description="Python Multi-threaded Port Scanner")
    parser.add_argument("target", help="Target IP address or hostname")
    parser.add_argument("--start", type=int, default=1, help="Start port (default: 1)")
    parser.add_argument("--end", type=int, default=655535, help="End port (default: 1024)")
    parser.add_argument("--threads", type=int, default=100, help="Number of threads (default: 100)")
    
    args = parser.parse_args()
    
    target = args.target
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"Error: Could not resolve hostname {target}")
        return

    print(f"Starting scan on host: {target_ip}")
    print(f"Scanning ports {args.start} to {args.end}...")
    start_time = time.time()

    q = Queue()

    for x in range(args.threads):
        t = threading.Thread(target=threader, args=(target_ip, q))
        t.daemon = True
        t.start()

    for worker in range(args.start, args.end + 1):
        q.put(worker)

    q.join()

    print(f"Scan completed in {time.time() - start_time:.2f} seconds")

if __name__ == "__main__":
    main()
