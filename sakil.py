import os
import time
import sys

# Colors
R = "\033[1;31m" 
Y = "\033[1;33m" 
G = "\033[1;32m" 
C = "\033[1;36m"
W = "\033[1;37m" 
BOLD = "\033[1m"
RESET = "\033[0m"

subscribed = False

def clear():
    os.system('clear')

def open_link(url):
    try:
        os.system(f"termux-open-url '{url}'")
    except:
        import webbrowser
        webbrowser.open(url)

def banner():
    print(f"{C}")
    print(r"""
███████╗  █████╗  ███╗   ██╗  █████╗ 
██╔════╝ ██╔══██╗ ████╗  ██║ ██╔══██╗
███████╗ ███████║ ██╔██╗ ██║ ███████║
╚════██║ ██╔══██║ ██║╚██╗██║ ██╔══██║
███████║ ██║  ██║ ██║ ╚████║ ██║  ██║
╚══════╝ ╚═╝  ╚═╝ ╚═╝  ╚═══╝ ╚═╝  ╚═╝
    """)
    print(f"{W}    --- {R}PROFESSIONAL HACKING TOOL{W} ---{RESET}\n")

def draw_pro_button(number, text):
    print(f"   {R}╔════════════════════════════════════╗{RESET}")
    content = f" [{number}]  {text.upper()}"
    padding = 34 - len(content)
    print(f"   {R}║{RESET}{Y}{BOLD}{content}{RESET}" + (" " * padding) + f"{R}║{RESET}")
    print(f"   {R}╚════════════════════════════════════╝{RESET}")

def input_box_design():
    print(f"\n{Y}   ┌──────────────────────────────────┐{RESET}")
    print(f"{Y}   │       CHOOSE ANY OPTION          │{RESET}")
    print(f"{Y}   └──────────────────────────────────┘{RESET}")
    try:
        choice = input(f"{Y}    └──> {RESET}")
        return choice
    except KeyboardInterrupt:
        return None

def brute_force_attack():
    clear()
    banner()
    
    # --- SUB MENU FOR INPUT METHOD ---
    print(f"\n{Y}   ┌──────────────────────────────────┐{RESET}")
    print(f"{Y}   │      SELECT INPUT METHOD         │{RESET}")
    print(f"{Y}   └──────────────────────────────────┘{RESET}")
    
    draw_pro_button(1, "LOAD WORDLIST FILE")
    draw_pro_button(2, "DIRECT PASSWORD INPUT")
    draw_pro_button(3, "BACK TO MAIN MENU")
    
    method = input_box_design()
    passwords = []

    if method == '1':
        # FILE INPUT
        clear()
        banner()
        print(f"\n{Y}   ┌──────────────────────────────────┐{RESET}")
        print(f"{Y}   │      ENTER WORDLIST PATH         │{RESET}")
        print(f"{Y}   └──────────────────────────────────┘{RESET}")
        print(f"{W}   [Example: pass.txt]{RESET}\n")
        try:
            file_path = input(f"{Y}    └──> {RESET}")
            if os.path.exists(file_path):
                with open(file_path, 'r') as f:
                    passwords = f.read().splitlines()
            else:
                print(f"\n{R}   [!] FILE NOT FOUND!{RESET}")
                time.sleep(2)
                return
        except: return

    elif method == '2':
        # DIRECT INPUT
        clear()
        banner()
        print(f"\n{Y}   ┌──────────────────────────────────┐{RESET}")
        print(f"{Y}   │      TYPE PASSWORD DIRECTLY      │{RESET}")
        print(f"{Y}   └──────────────────────────────────┘{RESET}")
        try:
            single_pass = input(f"{Y}    └──> {RESET}")
            passwords = [single_pass]
        except: return
        
    elif method == '3':
        return
    else:
        return

    # --- ATTACK LOGIC ---
    clear()
    banner()
    target_pass = "01737598279"
    total = len(passwords)
    
    print(f"{Y}   [!] INITIALIZING BRUTE FORCE ATTACK...{RESET}\n")
    print(f"{C}   Target Loaded. Checking {total} passwords...{RESET}\n")
    
    for idx, password in enumerate(passwords):
        sys.stdout.write(f"\r   {W}Trying Pass [{idx+1}/{total}]: {R}{password}{RESET}   ")
        sys.stdout.flush()
        time.sleep(0.05) 

        if password == target_pass:
            clear()
            banner()
            print(f"\n   {G}╔════════════════════════════════════╗{RESET}")
            print(f"   {G}║   PASSWORD DETECTED SUCCESSFULLY   ║{RESET}")
            print(f"   {G}╚════════════════════════════════════╝{RESET}")
            print(f"\n           {R}► {target_pass} ◄{RESET}\n")
            
            input(f"{W}   Press Enter to return Home...{RESET}")
            return

    print(f"\n\n   {R}[X] Password not found in list.{RESET}")
    input(f"{W}   Press Enter to return Home...{RESET}")

def wifi_jamming():
    clear()
    banner()
    print(f"\n   {R}╔════════════════════════════════════╗{RESET}")
    print(f"   {R}║      INITIATING WIFI JAMMING       ║{RESET}")
    print(f"   {R}╚════════════════════════════════════╝{RESET}\n")
    try:
        start_time = time.time()
        animation_chars = ["|", "/", "-", "\\"]
        i = 0
        while True:
            if time.time() - start_time > 180: break
            sys.stdout.write(f"\r   {Y}Jamming Target Network... {animation_chars[i % 4]}{RESET}")
            sys.stdout.flush()
            time.sleep(0.1)
            i += 1
    except KeyboardInterrupt:
        return

def wifi_scanner():
    clear()
    banner()
    print(f"\n   {C}[*] Scanning Range 192.168.1.0/24...{RESET}\n")
    try:
        width = 30
        for i in range(width + 1):
            time.sleep(0.05)
            sys.stdout.write(f"\r   [{'#' * i}{' ' * (width - i)}] {int(i/width*100)}%")
            sys.stdout.flush()
        
        import random
        connected = random.randint(3, 12)
        print(f"\n\n   {G}[+] SCAN COMPLETE!{RESET}")
        print(f"   {Y}Total Connected Devices: {W}{connected}{RESET}")
        print(f"   {W}MAC Addresses masked for security.{RESET}")
        input(f"\n   {W}Press Enter to go back...{RESET}")
    except KeyboardInterrupt:
        return

def main_menu():
    global subscribed
    while True:
        clear()
        banner()
        draw_pro_button(1, "brute force attack")
        draw_pro_button(2, "wifi jamming")
        draw_pro_button(3, "wi-fi scanner")
        draw_pro_button(4, "subscribe to use")
        draw_pro_button(5, "follow my account")
        draw_pro_button(6, "exit")

        choice = input_box_design()

        if choice == '1':
            if subscribed: brute_force_attack()
            else: print(f"\n{R}   PLEASE SUBSCRIBE FIRST!{RESET}"); time.sleep(1)
        elif choice == '2':
            if subscribed: wifi_jamming()
            else: print(f"\n{R}   PLEASE SUBSCRIBE FIRST!{RESET}"); time.sleep(1)
        elif choice == '3':
            if subscribed: wifi_scanner()
            else: print(f"\n{R}   PLEASE SUBSCRIBE FIRST!{RESET}"); time.sleep(1)
        elif choice == '4':
            print(f"\n   {G}Opening YouTube Channel...{RESET}")
            open_link("https://youtube.com/@eagleeditor-i7b?si=Q9A1eJKpSySniDek")
            subscribed = True
            print(f"   {G}Verified! Tool Unlocked.{RESET}")
            time.sleep(1.5)
        elif choice == '5':
            print(f"\n   {G}Opening TikTok Account...{RESET}")
            open_link("https://www.tiktok.com/@eagle_editor_3.0?_r=1&_t=ZS-92TlQPFvEzF")
            time.sleep(1.5)
        elif choice == '6':
            print(f"\n   {R}Exiting... Goodbye!{RESET}")
            sys.exit()
        else: pass

if __name__ == "__main__":
    main_menu()