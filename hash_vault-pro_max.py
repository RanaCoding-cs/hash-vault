import os
import sys
import time
import json
import csv
import hashlib
import itertools
import string
from datetime import datetime
from functools import partial
from multiprocessing import Pool, cpu_count

# ==========================================
# 🎨 ANSI COLOR PALETTE (Cyberpunk Theme)
# ==========================================
class Colors:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    
    # Text Colors
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    
    # Bold Text Colors
    B_RED     = "\033[1;91m"
    B_GREEN   = "\033[1;92m"
    B_YELLOW  = "\033[1;93m"
    B_BLUE    = "\033[1;94m"
    B_MAGENTA = "\033[1;95m"
    B_CYAN    = "\033[1;96m"
    B_WHITE   = "\033[1;97m"

    # Background Colors
    BG_CYAN   = "\033[46m"
    BG_RED    = "\033[41m"
    BG_GREEN  = "\033[42m"

# ==========================================
# 🧹 SCREEN CLEAR FUNCTION
# ==========================================
def clear_screen():
    """টার্মিনাল স্ক্রিন সম্পূর্ণ পরিষ্কার করে"""
    os.system('cls' if os.name == 'nt' else 'clear')

# ==========================================
# 🚀 COLORFUL BANNER & HEADER
# ==========================================
def print_banner():
    C = Colors
    banner = f"""
{C.B_CYAN}╔═════════════════════════════════════════════════════════════════════╗{C.RESET}
{C.B_CYAN}║{C.RESET} {C.B_GREEN}██╗  ██╗ █████╗ ███████╗██╗  ██╗ {C.B_YELLOW}[ HASH CRACKER PRO-MAX ]           {C.B_CYAN}║{C.RESET}
{C.B_CYAN}║{C.RESET} {C.B_GREEN}██║  ██║██╔══██╗██╔════╝██║  ██║ {C.B_MAGENTA}[ MULTI-CORE + SPEEDOMETER ]       {C.B_CYAN}║{C.RESET}
{C.B_CYAN}║{C.RESET} {C.B_GREEN}███████║███████║███████╗███████║                                    {C.B_CYAN}║{C.RESET}
{C.B_CYAN}║{C.RESET} {C.B_GREEN}██╔══██║██╔══██║╚════██║██╔══██║ {C.B_WHITE}Auto-Detect & Dynamic Vault        {C.B_CYAN}║{C.RESET}
{C.B_CYAN}║{C.RESET} {C.B_GREEN}██║  ██║██║  ██║███████║██║  ██║                                    {C.B_CYAN}║{C.RESET}
{C.B_CYAN}╠═════════════════════════════════════════════════════════════════════╣{C.RESET}
{C.B_CYAN}║{C.RESET} {C.B_YELLOW}[+] Engine  :{C.RESET} {C.B_WHITE}Multi-Core CPU Parallel Processing ({cpu_count()} Cores Detected) {C.B_CYAN}║{C.RESET}
{C.B_CYAN}║{C.RESET} {C.B_YELLOW}[+] Features:{C.RESET} {C.B_GREEN}Smart Charset {C.CYAN}| {C.B_MAGENTA}Speedometer (H/s) {C.CYAN}| {C.B_YELLOW}JSON/CSV Vault    {C.B_CYAN}║{C.RESET}
{C.B_CYAN}╚═════════════════════════════════════════════════════════════════════╝{C.RESET}
"""
    print(banner)

# ==========================================
# ⚙️ REAL MULTI-CORE BRUTE FORCE ENGINE
# ==========================================
HISTORY_FILE = "hash_history.json"

def auto_detect_algo(hash_str):
    clean_hash = hash_str.strip().replace(" ", "").lower()
    length = len(clean_hash)
    if length == 32: return "md5"
    if length == 40: return "sha1"
    if length == 64: return "sha256"
    if length == 128: return "sha512"
    return None

def check_candidate(candidate_tuple, algo, target_hash):
    """মাল্টিপ্রসেসিং ওয়ার্কার ফাংশন যা আসল হ্যাশ চেক করে"""
    plain_text = "".join(candidate_tuple)
    hasher = hashlib.new(algo)
    hasher.update(plain_text.encode('utf-8'))
    if hasher.hexdigest() == target_hash:
        return plain_text
    return None

def real_brute_force(target_hash, algo, charset, max_len):
    """বাস্তব ব্রুট-ফোর্স মাল্টিপ্রসেসিং সার্চ ইঞ্জিন"""
    start_time = time.time()
    num_cores = cpu_count()
    total_attempts = 0

    for length in range(1, max_len + 1):
        print(f"{Colors.B_CYAN}[>] Searching length {length}...{Colors.RESET}")
        combinations = itertools.product(charset, repeat=length)
        
        worker_func = partial(check_candidate, algo=algo, target_hash=target_hash)
        
        with Pool(processes=num_cores) as pool:
            pbar_attempts = 0
            for result in pool.imap(worker_func, combinations, chunksize=5000):
                pbar_attempts += 1
                if result:
                    elapsed = time.time() - start_time
                    pool.terminate()
                    pool.join()
                    return result, (total_attempts + pbar_attempts), elapsed
            
            total_attempts += (len(charset) ** length)

    elapsed = time.time() - start_time
    return None, total_attempts, elapsed

def save_to_history(hash_val, algo, plain_text, attempts, time_taken):
    history = []
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, 'r') as f:
                history = json.load(f)
        except:
            history = []
            
    history.append({
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "hash": hash_val,
        "algo": algo.upper(),
        "plain_text": plain_text,
        "attempts": attempts,
        "time_sec": round(time_taken, 4)
    })
    
    with open(HISTORY_FILE, 'w') as f:
        json.dump(history, f, indent=4)

# ==========================================
# 🖥️ MENU OPTIONS DISPLAY
# ==========================================
def show_menu():
    print_banner()
    C = Colors
    print(f" {C.B_YELLOW}[1]{C.RESET} {C.B_WHITE}Detect & Crack Hash (Real Engine){C.RESET}")
    print(f" {C.B_YELLOW}[2]{C.RESET} {C.B_WHITE}Generate Hash from Text (MD5, SHA1, SHA256, SHA512){C.RESET}")
    print(f" {C.B_YELLOW}[3]{C.RESET} {C.B_WHITE}View Cracked History (JSON Vault){C.RESET}")
    print(f" {C.B_YELLOW}[4]{C.RESET} {C.B_WHITE}Export History (CSV / TXT){C.RESET}")
    print(f" {C.B_YELLOW}[5]{C.RESET} {C.B_RED}Clear History Vault{C.RESET}")
    print(f" {C.B_YELLOW}[6]{C.RESET} {C.B_CYAN}Exit Tool{C.RESET}\n")

# ==========================================
# 🔄 MAIN LOOP
# ==========================================
def main():
    C = Colors
    clear_screen()
    
    while True:
        show_menu()
        choice = input(f"{C.B_MAGENTA}┌──({C.B_CYAN}Rana-Vault{C.B_MAGENTA})-[{C.B_GREEN}~/Main Menu{C.B_MAGENTA}]\n└─{C.B_YELLOW}Select Option (1-6) ► {C.RESET}").strip()
        
        if choice == '1':
            print(f"\n{C.B_CYAN}════════════════ [ REAL HASH CRACKER ] ════════════════{C.RESET}\n")
            target_hash = input(f"{C.B_WHITE}Enter Hash Value: {C.RESET}").strip().replace(" ", "").lower()
            
            algo = auto_detect_algo(target_hash)
            if algo:
                print(f"{C.B_GREEN}[+] Detected Algorithm:{C.RESET} {C.B_YELLOW}{algo.upper()}{C.RESET}")
            else:
                algo = input(f"{C.B_RED}[!] Auto-detect failed. Enter algo (md5/sha1/sha256/sha512): {C.RESET}").strip().lower()
            
            print(f"\n{C.B_CYAN}Select Charset Mode:{C.RESET}")
            print(f" {C.B_YELLOW}[1]{C.RESET} Numbers Only (0-9)")
            print(f" {C.B_YELLOW}[2]{C.RESET} Lowercase Alphabets (a-z)")
            print(f" {C.B_YELLOW}[3]{C.RESET} Alphanumeric (a-z, A-Z, 0-9)")
            print(f" {C.B_YELLOW}[4]{C.RESET} Full Charset + Space + Symbols (All-in-One)")
            print(f" {C.B_YELLOW}[5]{C.RESET} Custom Characters Input")
            
            c_mode = input(f"\n{C.B_YELLOW}Choose Mode (1-5) [Default 3]: {C.RESET}").strip() or "3"
            
            if c_mode == '1': charset = string.digits
            elif c_mode == '2': charset = string.ascii_lowercase
            elif c_mode == '4': charset = string.ascii_letters + string.digits + string.punctuation + " "
            elif c_mode == '5': charset = input(f"{C.B_YELLOW}Enter custom characters: {C.RESET}")
            else: charset = string.ascii_letters + string.digits

            try:
                max_len = int(input(f"{C.B_WHITE}Enter Max Password Length to search (e.g., 4-15): {C.RESET}") or "5")
            except ValueError:
                max_len = 5

            print(f"\n{C.B_YELLOW}[*] Multi-Core Engine Running on {cpu_count()} CPU Cores... Please wait...{C.RESET}\n")
            
            found_pass, attempts, elapsed = real_brute_force(target_hash, algo, charset, max_len)

            if found_pass:
                speed = attempts / elapsed if elapsed > 0 else 0
                print(f"\n{C.BG_GREEN}{C.B_WHITE} SUCCESS {C.RESET} {C.B_GREEN}Hash Successfully Cracked!{C.RESET}")
                print(f"{C.B_WHITE}Key Found   :{C.RESET} {C.B_YELLOW}{Colors.BOLD}{found_pass}{C.RESET}")
                print(f"{C.B_WHITE}Attempts    :{C.RESET} {C.B_CYAN}{attempts:,}{C.RESET}")
                print(f"{C.B_WHITE}Speed       :{C.RESET} {C.B_CYAN}{speed:.2f} H/s{C.RESET}")
                print(f"{C.B_WHITE}Time Elapsed:{C.RESET} {C.B_CYAN}{elapsed:.4f} seconds{C.RESET}")
                save_to_history(target_hash, algo, found_pass, attempts, elapsed)
            else:
                print(f"\n{C.BG_RED}{C.B_WHITE} FAILED {C.RESET} {C.B_RED}Password not found within max length {max_len}!{C.RESET}")
                print(f"{C.B_WHITE}Total Tried :{C.RESET} {C.B_CYAN}{attempts:,} combinations{C.RESET}")

        elif choice == '2':
            print(f"\n{C.B_CYAN}════════════════ [ GENERATE HASH ] ════════════════{C.RESET}\n")
            text = input(f"{C.B_WHITE}Enter Plaintext: {C.RESET}")
            encoded_text = text.encode('utf-8')
            
            print(f"\n{C.B_GREEN}MD5   :{C.RESET} {hashlib.md5(encoded_text).hexdigest()}")
            print(f"{C.B_GREEN}SHA1  :{C.RESET} {hashlib.sha1(encoded_text).hexdigest()}")
            print(f"{C.B_GREEN}SHA256:{C.RESET} {hashlib.sha256(encoded_text).hexdigest()}")
            print(f"{C.B_GREEN}SHA512:{C.RESET} {hashlib.sha512(encoded_text).hexdigest()}")

        elif choice == '3':
            print(f"\n{C.B_CYAN}════════════════ [ CRACKED HISTORY ] ════════════════{C.RESET}\n")
            if os.path.exists(HISTORY_FILE):
                with open(HISTORY_FILE, 'r') as f:
                    data = json.load(f)
                    print(json.dumps(data, indent=2))
            else:
                print(f"{C.B_RED}[!] No history found yet.{C.RESET}")

        elif choice == '4':
            print(f"\n{C.B_GREEN}[+] Exporting history to vault_export.csv...{C.RESET}")
            if os.path.exists(HISTORY_FILE):
                with open(HISTORY_FILE, 'r') as f:
                    data = json.load(f)
                with open("vault_export.csv", "w", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(["Timestamp", "Hash", "Algo", "Plain Text", "Attempts", "Time (sec)"])
                    for item in data:
                        writer.writerow([item.get('timestamp'), item.get('hash'), item.get('algo'), item.get('plain_text'), item.get('attempts', 'N/A'), item.get('time_sec')])
                print(f"{C.B_YELLOW}[✓] Exported to 'vault_export.csv' successfully!{C.RESET}")
            else:
                print(f"{C.B_RED}[!] No history to export.{C.RESET}")

        elif choice == '5':
            if os.path.exists(HISTORY_FILE):
                os.remove(HISTORY_FILE)
                print(f"\n{C.B_RED}[✓] History Vault Cleared Successfully!{C.RESET}")
            else:
                print(f"\n{C.B_YELLOW}[!] Vault is already empty.{C.RESET}")

        elif choice == '6':
            print(f"\n{C.B_MAGENTA}Exiting HashVault. Good luck, Rana! 🔥{C.RESET}\n")
            sys.exit()

        else:
            print(f"{C.B_RED}[!] Invalid choice! Try again.{C.RESET}")

        input(f"\n{C.B_CYAN}Press [{C.B_YELLOW}Enter{C.B_CYAN}] to return to main menu...{C.RESET}")
        clear_screen()

if __name__ == "__main__":
    main()
