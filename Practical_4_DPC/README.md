# Practical 4: Port Scanner and Detection System

## Aim
To build a Python port scanner and detect scanning attempts.

## Objectives
1.  **Red Team**: Automate port scanning using Python.
2.  **Blue Team**: Detect suspicious scan attempts using Scapy.

## Prerequisites
-   Python 3.x
-   `scapy` library (for Blue Team task)
-   Root/Sudo privileges (for Blue Team task)
-   Perform on Kali linux for better results

## Installation

1.  **Create a virtual environment**:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

2.  **Install dependencies**:
    ```bash
    pip install scapy
    ```

## Usage

### Blue Team: Start the Detector
The detector must be running *before* the scan starts to catch it. It requires `sudo` to sniff network traffic.

```bash
sudo ./.venv/bin/python3 detector.py
```
*Keep this terminal open.*

### Red Team: Run the Scanner
Open a new terminal and run the scanner against the target (e.g., localhost).

```bash
./.venv/bin/python3 scanner.py localhost
```

### Expected Output
-   **Scanner**: Will list all open ports found on the target.
-   **Detector**: Will print an alert message when it detects multiple SYN packets from the same IP.

```text
[ALERT] Port Scan Detected from IP: 127.0.0.1 (16 SYN packets in 5s)
```

## Files
-   `scanner.py`: Multi-threaded TCP Connect scanner.
-   `detector.py`: Scapy-based packet sniffer for detecting SYN scans.

## Author
Dhirali Darji
