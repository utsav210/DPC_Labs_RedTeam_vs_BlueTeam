import requests
import time
import random
import sys

TARGET_URL = "http://127.0.0.1:5000"

def brute_force_attack():
    print("[*] Starting Brute Force Attack Simulation...")
    login_url = f"{TARGET_URL}/login"
    usernames = ["admin", "user", "root", "test"]
    passwords = ["123456", "password", "admin123", "qwerty", "securepassword"]

    for _ in range(20):
        username = random.choice(usernames)
        password = random.choice(passwords)
        
        try:
            response = requests.post(login_url, data={'username': username, 'password': password})
            if response.status_code == 200:
                print(f"[+] Login Success: {username}:{password}")
            else:
                print(f"[-] Login Failed: {username}:{password} (Status: {response.status_code})")
        except requests.exceptions.ConnectionError:
            print("[!] Connection Error. Is the server running?")
            return

        time.sleep(0.1) # Fast attack

def directory_scanning_attack():
    print("\n[*] Starting Directory Scanning Simulation...")
    paths = [
        "/admin", "/backup", "/config", "/db.sql", "/private", 
        "/uploads", "/images", "/css", "/js", "/login"
    ]

    for path in paths:
        url = f"{TARGET_URL}{path}"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                print(f"[+] Found: {path} (Status: 200)")
            elif response.status_code == 403:
                print(f"[-] Forbidden: {path} (Status: 403)")
            elif response.status_code == 404:
                print(f"[-] Not Found: {path} (Status: 404)")
            else:
                print(f"[*] {path} (Status: {response.status_code})")
        except requests.exceptions.ConnectionError:
            print("[!] Connection Error. Is the server running?")
            return
        
        time.sleep(0.2)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "brute":
            brute_force_attack()
        elif sys.argv[1] == "scan":
            directory_scanning_attack()
        else:
            print("Usage: python attack_sim.py [brute|scan]")
            print("Running both by default...")
            brute_force_attack()
            directory_scanning_attack()
    else:
        brute_force_attack()
        directory_scanning_attack()
