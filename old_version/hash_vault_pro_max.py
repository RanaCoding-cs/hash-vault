import hashlib
import time
import itertools
import string
import sys
import multiprocessing
import json
import os
import csv
from datetime import datetime
from functools import partial

# Terminal ANSI Colors
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    YELLOW = '\033[33m'

HISTORY_FILE = "hash_history.json"

# Framed ASCII Block Banner
BANNER = f"""{Colors.OKGREEN}{Colors.BOLD}
╔══════════════════════════════════════════════════════════════╗
║  ██╗  ██╗ █████╗ ███████╗██╗  ██╗                            ║
║  ██║  ██║██╔══██╗██╔════╝██║  ██║  [ HASH CRACKER PRO-MAX ]  ║
║  ███████║███████║███████╗███████║  [ MULTI-CORE + SPEEDOMETER ]║
║  ██╔══██║██╔══██║╚════██║██╔══██║                            ║
║  ██║  ██║██║  ██║███████║██║  ██║  Auto-Detect & Export Vault║
║  ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝                            ║
╠══════════════════════════════════════════════════════════════╣
║  [+] Engine    : Multi-Core CPU Parallel Processing          ║
║  [+] Feature   : Smart Charset / Speedometer (H/s) / CSV Export║
╚══════════════════════════════════════════════════════════════╝
{Colors.ENDC}"""

def get_charset_choice():
    """Lets user pick specific character set for dramatic speed increase"""
    print(f"\n{Colors.OKCYAN}┌──[ SELECT CHARACTER SET ]────────────────────────────────┐{Colors.ENDC}")
    print(f"{Colors.OKCYAN}│{Colors.ENDC}  [1] Numeric Only (0-9)              -> {Colors.YELLOW}Fastest (For PINs){Colors.ENDC}")
    print(f"{Colors.OKCYAN}│{Colors.ENDC}  [2] Lowercase Alphabets (a-z)       -> {Colors.OKGREEN}Very Fast{Colors.ENDC}")
    print(f"{Colors.OKCYAN}│{Colors.ENDC}  [3] Alphanumeric (a-z, A-Z, 0-9)    -> {Colors.BOLD}Standard Default{Colors.ENDC}")
    print(f"{Colors.OKCYAN}│{Colors.ENDC}  [4] Full Charset (Letters + Digits + Special Symbols)")
    print(f"{Colors.OKCYAN}│{Colors.ENDC}  [5] Custom Character Set")
    print(f"{Colors.OKCYAN}└──────────────────────────────────────────────────────────┘{Colors.ENDC}")
    
    choice = input(f"{Colors.OKGREEN}Select Charset Option (1-5) [Default 3]: {Colors.ENDC}").strip() or "3"
    
    if choice == '1':
        return string.digits, "Numeric (0-9)"
    elif choice == '2':
        return string.ascii_lowercase, "Lowercase (a-z)"
    elif choice == '4':
        return string.ascii_letters + string.digits + string.punctuation, "Full (All Symbols)"
    elif choice == '5':
        custom_str = input(f"{Colors.WARNING}Enter your custom characters: {Colors.ENDC}").strip()
        return (custom_str if custom_str else string.ascii_letters + string.digits), "Custom Set"
    else:
        return string.ascii_letters + string.digits, "Alphanumeric (a-z, A-Z, 0-9)"

def format_speed(hashes_per_sec):
    """Formats H/s into readable kH/s or MH/s"""
    if hashes_per_sec >= 1_000_000:
        return f"{hashes_per_sec / 1_000_000:.2f} MH/s"
    elif hashes_per_sec >= 1_000:
        return f"{hashes_per_sec / 1_000:.2f} kH/s"
    else:
        return f"{hashes_per_sec:.2f} H/s"

def save_to_history(hash_val, hash_type, password, duration, attempts, speed):
    """Saves cracked hash details into a JSON file"""
    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "hash": hash_val,
        "hash_type": hash_type.upper(),
        "password": password,
        "time_taken_sec": round(duration, 4),
        "attempts": attempts,
        "speed": speed
    }
    
    history = []
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r") as f:
                history = json.load(f)
        except Exception:
            history = []
            
    history.append(entry)
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

def view_history():
    """Displays history in Raw Table or Pure JSON format"""
    if not os.path.exists(HISTORY_FILE):
        print(f"\n{Colors.FAIL}[!] No cracked history found!{Colors.ENDC}")
        return
    
    try:
        with open(HISTORY_FILE, "r") as f:
            history = json.load(f)
    except Exception:
        print(f"\n{Colors.FAIL}[!] History file is corrupted or empty.{Colors.ENDC}")
        return

    if not history:
        print(f"\n{Colors.WARNING}[!] History vault is empty.{Colors.ENDC}")
        return

    print(f"\n{Colors.OKCYAN}┌──[ SELECT VIEW MODE ]────────────────────────────────┐{Colors.ENDC}")
    print(f"{Colors.OKCYAN}│{Colors.ENDC}  [1] Formatted Raw/Table View")
    print(f"{Colors.OKCYAN}│{Colors.ENDC}  [2] Pure JSON View")
    print(f"{Colors.OKCYAN}└──────────────────────────────────────────────────────┘{Colors.ENDC}")
    
    sub_choice = input(f"{Colors.OKGREEN}Choice (1-2): {Colors.ENDC}").strip()

    if sub_choice == '2':
        print(f"\n{Colors.YELLOW}=================== JSON RAW VIEW ==================={Colors.ENDC}")
        print(json.dumps(history, indent=4))
        print(f"{Colors.YELLOW}====================================================={Colors.ENDC}\n")
    else:
        print(f"\n{Colors.OKGREEN}╔════════════════════════════════════════════ CRACKED HISTORY ════════════════════════════════════════════╗{Colors.ENDC}")
        print(f"{Colors.BOLD}│ {'Date & Time':<19} │ {'Hash Type':<9} │ {'Password':<15} │ {'Attempts':<10} │ {'Speed':<10} │ {'Hash (Short)':<15} │{Colors.ENDC}")
        print("╠═════════════════════╬═══════════╬═════════════════╬════════════╬════════════╬═════════════════╣")
        for item in history:
            trunc_hash = item['hash'][:12] + "..." if len(item['hash']) > 15 else item['hash']
            spd = item.get('speed', 'N/A')
            print(f"│ {item['timestamp']:<19} │ {item['hash_type']:<9} │ {Colors.OKGREEN}{item['password']:<15}{Colors.ENDC} │ {item['attempts']:<10,} │ {spd:<10} │ {trunc_hash:<15} │")
        print(f"{Colors.OKGREEN}╚═════════════════════════════════════════════════════════════════════════════════════════════════════════╝{Colors.ENDC}\n")

def export_history():
    """Exports saved history to CSV or TXT file"""
    if not os.path.exists(HISTORY_FILE):
        print(f"\n{Colors.FAIL}[!] No history to export.{Colors.ENDC}")
        return

    try:
        with open(HISTORY_FILE, "r") as f:
            history = json.load(f)
    except Exception:
        print(f"\n{Colors.FAIL}[!] Failed to read history.{Colors.ENDC}")
        return

    print(f"\n{Colors.OKCYAN}┌──[ EXPORT FORMAT ]────────────────────────────────────┐{Colors.ENDC}")
    print(f"{Colors.OKCYAN}│{Colors.ENDC}  [1] Export as CSV File (cracked_hashes.csv)")
    print(f"{Colors.OKCYAN}│{Colors.ENDC}  [2] Export as Plain Text File (cracked_hashes.txt)")
    print(f"{Colors.OKCYAN}└───────────────────────────────────────────────────────┘{Colors.ENDC}")
    
    choice = input(f"{Colors.OKGREEN}Select Option (1-2): {Colors.ENDC}").strip()

    if choice == '1':
        filename = "cracked_hashes.csv"
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "Hash Type", "Original Password", "Hash Value", "Attempts", "Time (sec)", "Speed"])
            for item in history:
                writer.writerow([item['timestamp'], item['hash_type'], item['password'], item['hash'], item['attempts'], item['time_taken_sec'], item.get('speed', 'N/A')])
        print(f"\n{Colors.OKGREEN}[✓] History successfully exported to '{filename}'!{Colors.ENDC}")

    elif choice == '2':
        filename = "cracked_hashes.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write("=== CRACKED HASHES REPORT ===\n\n")
            for item in history:
                f.write(f"Timestamp : {item['timestamp']}\n")
                f.write(f"Password  : {item['password']}\n")
                f.write(f"Hash Type : {item['hash_type']}\n")
                f.write(f"Hash      : {item['hash']}\n")
                f.write(f"Speed     : {item.get('speed', 'N/A')}\n")
                f.write("-" * 40 + "\n")
        print(f"\n{Colors.OKGREEN}[✓] History successfully exported to '{filename}'!{Colors.ENDC}")

def clear_history():
    """Deletes the history file"""
    if not os.path.exists(HISTORY_FILE):
        print(f"\n{Colors.WARNING}[!] History file does not exist.{Colors.ENDC}")
        return
        
    confirm = input(f"\n{Colors.FAIL}[?] Are you sure you want to clear ALL history? (y/N): {Colors.ENDC}").strip().lower()
    if confirm == 'y':
        os.remove(HISTORY_FILE)
        print(f"{Colors.OKGREEN}[✓] History cleared successfully!{Colors.ENDC}")
    else:
        print(f"{Colors.OKCYAN}[i] Action cancelled.{Colors.ENDC}")

def detect_hash_type(hash_str):
    """Detects hash algorithm based on hex length"""
    clean_hash = hash_str.strip().lower()
    length = len(clean_hash)
    
    if not all(c in '0123456789abcdef' for c in clean_hash):
        return None

    if length == 32:
        return 'md5'
    elif length == 40:
        return 'sha1'
    elif length == 64:
        return 'sha256'
    elif length == 128:
        return 'sha512'
    else:
        return None

def single_hash_check(candidate_tuple, hash_algo, target_hash):
    """Worker function for multiprocessing."""
    plain_text = "".join(candidate_tuple)
    hasher = hashlib.new(hash_algo)
    hasher.update(plain_text.encode('utf-8'))
    if hasher.hexdigest() == target_hash:
        return plain_text
    return None

def multiprocess_brute_force(target_hash, hash_algo, charset, max_len=5):
    """Cracks hash using parallel multi-core processes."""
    start_time = time.time()
    num_cores = multiprocessing.cpu_count()
    true_total_attempts = 0

    # Calculate total search space
    total_combinations = sum(len(charset)**l for l in range(1, max_len + 1))

    print(f"\n{Colors.WARNING}┌──[ ENGINE STATUS ]──────────────────────────────────────┐{Colors.ENDC}")
    print(f"{Colors.WARNING}│{Colors.ENDC} {Colors.OKCYAN}[*] CPU Cores Active {Colors.ENDC}: {Colors.BOLD}{num_cores} Cores{Colors.ENDC}")
    print(f"{Colors.WARNING}│{Colors.ENDC} {Colors.OKCYAN}[*] Algorithm        {Colors.ENDC}: {Colors.BOLD}{hash_algo.upper()}{Colors.ENDC}")
    print(f"{Colors.WARNING}│{Colors.ENDC} {Colors.OKCYAN}[*] Max Length       {Colors.ENDC}: {Colors.BOLD}{max_len} Characters{Colors.ENDC}")
    print(f"{Colors.WARNING}│{Colors.ENDC} {Colors.OKCYAN}[*] Search Space     {Colors.ENDC}: {Colors.YELLOW}{total_combinations:,} Max Combinations{Colors.ENDC}")
    print(f"{Colors.WARNING}└──────────────────────────────────────────────────────────┘{Colors.ENDC}\n")

    for length in range(1, max_len + 1):
        print(f"{Colors.OKCYAN}[>] Searching length {length}...{Colors.ENDC}")

        combinations = itertools.product(charset, repeat=length)
        worker_func = partial(single_hash_check, hash_algo=hash_algo, target_hash=target_hash)
        chunk_size = 2500

        with multiprocessing.Pool(processes=num_cores) as pool:
            pbar_attempts = 0
            for res in pool.imap(worker_func, combinations, chunksize=chunk_size):
                pbar_attempts += 1
                if res:
                    final_attempts = true_total_attempts + pbar_attempts
                    elapsed_time = time.time() - start_time
                    pool.terminate()
                    pool.join()
                    return res, final_attempts, elapsed_time

            true_total_attempts += len(charset)**length

    elapsed_time = time.time() - start_time
    return None, true_total_attempts, elapsed_time

def main():
    while True:
        print(BANNER)
        print(f" {Colors.BOLD}[1]{Colors.ENDC} Detect & Crack Hash")
        print(f" {Colors.BOLD}[2]{Colors.ENDC} Generate Hash from Text")
        print(f" {Colors.BOLD}[3]{Colors.ENDC} View Cracked History (Raw / JSON)")
        print(f" {Colors.BOLD}[4]{Colors.ENDC} Export History (CSV / TXT)")
        print(f" {Colors.BOLD}[5]{Colors.ENDC} Clear History Vault")
        print(f" {Colors.BOLD}[6]{Colors.ENDC} Exit")
        
        choice = input(f"\n{Colors.OKGREEN}Select Option (1-6): {Colors.ENDC}").strip()

        if choice == '1':
            user_hash = input(f"\n{Colors.BOLD}Enter Hash Value: {Colors.ENDC}").strip()
            
            detected_algo = detect_hash_type(user_hash)
            if not detected_algo:
                print(f"\n{Colors.FAIL}[!] Error: Invalid or Unsupported Hash Format!{Colors.ENDC}")
                input(f"\n{Colors.WARNING}Press Enter to return to main menu...{Colors.ENDC}")
                continue

            print(f"\n{Colors.OKGREEN}[✓] Hash Type Detected: {Colors.BOLD}{detected_algo.upper()}{Colors.ENDC}")
            
            # Smart Charset Selection
            selected_charset, charset_label = get_charset_choice()
            
            try:
                max_len = int(input(f"{Colors.WARNING}Enter Max Password Length (Recommended 4-6): {Colors.ENDC}") or "5")
            except ValueError:
                max_len = 5

            password, attempts, duration = multiprocess_brute_force(user_hash, detected_algo, selected_charset, max_len)

            # Calculate Speedometer
            h_per_sec = attempts / duration if duration > 0 else 0
            formatted_speed = format_speed(h_per_sec)

            # Output Box
            print(f"\n{Colors.OKGREEN}╔══════════════════════ RESULT ════════════════════════════╗{Colors.ENDC}")
            if password:
                print(f"{Colors.OKGREEN}║ STATUS    : SUCCESS                                      ║{Colors.ENDC}")
                print(f"{Colors.OKGREEN}║ PASSWORD  : {Colors.BOLD}{Colors.HEADER}{password:<44}{Colors.ENDC}{Colors.OKGREEN}║{Colors.ENDC}")
                print(f"{Colors.OKGREEN}║ HASH TYPE : {detected_algo.upper():<44}║{Colors.ENDC}")
                print(f"{Colors.OKGREEN}║ CHARSET   : {charset_label:<44}║{Colors.ENDC}")
                print(f"{Colors.OKGREEN}║ ATTEMPTS  : {attempts:<44,}║{Colors.ENDC}")
                print(f"{Colors.OKGREEN}║ SPEED     : {formatted_speed:<44}║{Colors.ENDC}")
                print(f"{Colors.OKGREEN}║ TIME      : {f'{duration:.4f} Seconds':<44}║{Colors.ENDC}")
                
                # Auto Save
                save_to_history(user_hash, detected_algo, password, duration, attempts, formatted_speed)
                print(f"{Colors.OKGREEN}║ VAULT     : Saved to History Log                         ║{Colors.ENDC}")
            else:
                print(f"{Colors.FAIL}║ STATUS    : FAILED (Not found in length {max_len})             ║{Colors.ENDC}")
                print(f"{Colors.FAIL}║ ATTEMPTS  : {attempts:<44,}║{Colors.ENDC}")
                print(f"{Colors.FAIL}║ SPEED     : {formatted_speed:<44}║{Colors.ENDC}")
                print(f"{Colors.FAIL}║ TIME      : {f'{duration:.4f} Seconds':<44}║{Colors.ENDC}")
            print(f"{Colors.OKGREEN}╚══════════════════════════════════════════════════════════╝{Colors.ENDC}\n")

        elif choice == '2':
            text = input(f"\n{Colors.BOLD}Enter Plaintext: {Colors.ENDC}")
            print(f"\n{Colors.OKCYAN}┌──[ GENERATED HASHES ]──────────────────────────────────┐{Colors.ENDC}")
            print(f"{Colors.OKCYAN}│{Colors.ENDC} MD5    : {hashlib.md5(text.encode()).hexdigest()}")
            print(f"{Colors.OKCYAN}│{Colors.ENDC} SHA1   : {hashlib.sha1(text.encode()).hexdigest()}")
            print(f"{Colors.OKCYAN}│{Colors.ENDC} SHA256 : {hashlib.sha256(text.encode()).hexdigest()}")
            print(f"{Colors.OKCYAN}└────────────────────────────────────────────────────────┘{Colors.ENDC}\n")

        elif choice == '3':
            view_history()

        elif choice == '4':
            export_history()

        elif choice == '5':
            clear_history()

        elif choice == '6':
            print("\nExiting tool...")
            sys.exit(0)

        input(f"\n{Colors.WARNING}Press Enter to return to main menu...{Colors.ENDC}")

if __name__ == "__main__":
    main()
