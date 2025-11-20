# Practical 10: Threat Modeling & Automated Defensive Alerting

This project demonstrates a Red Team vs. Blue Team scenario where we simulate attacks on a mock server and automate defensive alerting.

## Prerequisites

- Python 3.x
- `pip` (Python package manager)

## Installation

1.  Clone the repository or download the files.
2.  Install the required Python packages:

    ```bash
    pip install flask requests
    ```

## Usage

To run the practical, you will need three separate terminal windows.

### 1. Start the Mock Server (Target)

This script runs a Flask web server that logs all requests to `access.log`.

```bash
python server.py
```
*The server will start on `http://127.0.0.1:5000`.*

### 2. Start the Defender (Blue Team)

This script monitors `access.log` in real-time and alerts on suspicious activity.

```bash
python defend_alert.py
```
*Keep this running to see alerts in real-time.*

### 3. Run the Attack Simulation (Red Team)

This script simulates Brute Force and Directory Scanning attacks against the server.

```bash
python attack_sim.py
```

## Output

-   **Console**: The `defend_alert.py` terminal will show alerts as they are detected.
-   **File**: Alerts are also saved to `alerts.log`.

### Example Alert Output
```text
[2025-11-20 16:51:54] ALERT: Potential Brute Force Attack detected from 127.0.0.1 (Multiple 401s on /login)
[2025-11-20 16:51:56] ALERT: Potential Directory Scanning detected from 127.0.0.1 (Multiple 403/404s)
```
## Author
Utsav Gandhi

