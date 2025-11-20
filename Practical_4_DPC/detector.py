from scapy.all import *
from collections import defaultdict
import time
import threading

# Configuration
THRESHOLD = 15  # Number of packets
TIME_WINDOW = 5 # Seconds

# Store packet counts: {ip: [timestamp1, timestamp2, ...]}
packet_counts = defaultdict(list)
lock = threading.Lock()

def detect_scan(packet):
    if packet.haslayer(TCP) and packet[TCP].flags == 'S' and packet.haslayer(IP):  # TCP SYN flag and IP layer
        src_ip = packet[IP].src
        current_time = time.time()
        
        with lock:
            # Add current timestamp
            packet_counts[src_ip].append(current_time)
            
            # Clean up old timestamps
            packet_counts[src_ip] = [t for t in packet_counts[src_ip] if current_time - t <= TIME_WINDOW]
            
            # Check threshold
            if len(packet_counts[src_ip]) > THRESHOLD:
                print(f"[ALERT] Port Scan Detected from IP: {src_ip} ({len(packet_counts[src_ip])} SYN packets in {TIME_WINDOW}s)")
                # Optional: Clear count to avoid spamming alerts for the same burst
                # packet_counts[src_ip] = [] 

def main():
    print("Starting Port Scan Detector (Blue Team)...")
    print(f"Threshold: {THRESHOLD} SYN packets in {TIME_WINDOW} seconds")
    try:
        # Sniff TCP packets
        sniff(filter="tcp", prn=detect_scan, store=0)
        print("\nStopping monitoring...")
    except KeyboardInterrupt:
        print("\nStopping monitoring...")
    except PermissionError:
        print("Error: This script requires root privileges. Try running with sudo.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
