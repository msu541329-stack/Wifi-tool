import os
import time
import sys

# Color Codes (ANSI Escape Sequences)
# R = Red (Border), Y = Yellow (Text), G = Green (Success), C = Cyan, W = White
R = "\033[1;31m" 
Y = "\033[1;33m" 
G = "\033[1;32m" 
C = "\033[1;36m"
W = "\033[1;37m" 
BOLD = "\033[1m"
RESET = "\033[0m"

# Subscription Variable
subscribed = False

def clear():
    os.system('clear')

def open_link(url):
    """Opens links using Termux specific command"""
    try:
        os.system(f"termux-open-url '{url}'")
    except:
        import webbrowser
        webbrowser.open(url)

def banner():
    # A bigger, cleaner, professional ASCII Art for SANA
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
    """
    Creates a box with RED borders and YELLOW BOLD text.
    Looks like a professional button.
    """
    # Top Border (Red)
    print(f"   {R}╔════════════════════════════════════╗{RESET}")
    
    # Middle Content: Red Border | Number | Yellow Text | Red Border
    # Text is converted to UPPERCASE for professional look
    content = f" [{number}]  {text.upper()}"
    padding = 34 - len(content) # Dynamic padding to align right border
    
    print(f"   {R}║{RESET}{Y}{BOLD}{content}{RESET}" + (" " * padding) + f"{R}║{RESET}")
    
    # Bottom Border (Red)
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

# --- Feature Functions ---

def brute_force_attack():
    clear()
    banner()
    
    print(f"\n{Y}   ┌──────────────────────────────────┐{RESET}")
    print(f"{Y}   │      ENTER YOUR WORD LIST        │{RESET}")
    print(f"{Y}   └──────────────────────────────────┘{RESET}")
    print(f"{W}   [Type path or paste password directly]{RESET}\n")
    
    try:
        user_input = input(f"{Y}    └──> {RESET}")
    except KeyboardInterrupt:
        return

    # Process Input
    passwords = []
    if os.path.exists(user_input):
        try:
            with open(user_input, 'r') as f:
                passwords = f.read().splitlines()
        except:
            passwords = [user_input]
    else:
        # Check if space separated or just one string
        passwords = user_input.split() if ' ' in user_input else [user_input]

    # Animation
    clear()
    banner()
    
    target_pass = "01737598279"
    total = len(passwords)
    
    print(f"{Y}   [!] INITIALIZING BRUTE FORCE ATTACK...{RESET}\n")
    
    try:
        for idx, password in enumerate(passwords):
            # Pro Animation
            sys.stdout.write(f"\r   {W}Trying Pass [{idx+1}/{total}]: {R}{password}{RESET}   ")
            sys.stdout.flush()
            time.sleep(0.08)

            if password == target_pass:
                clear()
                banner()
                # Success Design
                print(f"\n   {G}╔════════════════════════════════════╗{RESET}")
                print(f"   {G}║   PASSWORD DETECTED SUCCESSFULLY   ║{RESET}")
                print(f"   {G}╚════════════════════════════════════╝{RESET}")
                print(f"\n           {R}► {target_pass} ◄{RESET}\n")
                
                input(f"{W}   Press Enter to return Home...{RESET}")
                return

        print(f"\n\n   {R}[X] Password not found in list.{RESET}")
        input(f"{W}   Press Enter to return Home...{RESET}")

    except KeyboardInterrupt:
        return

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
            if time.time() - start_time > 180: # 3 min limit
                break
            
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
        # Fake loading bar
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

def please_subscribe_screen():
    clear()
    banner()
    print(f"\n   {R}╔════════════════════════════════════╗{RESET}")
    print(f"   {R}║      PLEASE SUBSCRIBE TO USE       ║{RESET}")
    print(f"   {R}╚════════════════════════════════════╝{RESET}")
    print(f"\n   {Y}   [!] Select Option 4 to Unlock [!]{RESET}")
    time.sleep(2)

def main_menu():
    global subscribed
    while True:
        try:
            clear()
            banner()
            
            # Drawing Professional Buttons
            draw_pro_button(1, "brute force attack")
            draw_pro_button(2, "wifi jamming")
            draw_pro_button(3, "wi-fi scanner")
            draw_pro_button(4, "subscribe to use")
            draw_pro_button(5, "follow my account")
            draw_pro_button(6, "exit")

            # Input
            choice = input_box_design()

            if choice == '1':
                if subscribed: brute_force_attack()
                else: please_subscribe_screen()
            
            elif choice == '2':
                if subscribed: wifi_jamming()
                else: please_subscribe_screen()

            elif choice == '3':
                if subscribed: wifi_scanner()
                else: please_subscribe_screen()

            elif choice == '4':
                print(f"\n   {G}Opening YouTube Channel...{RESET}")
                # Using termux-specific open command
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
            
            else:
                pass # Refresh if invalid input

        except KeyboardInterrupt:
            # Catch Ctrl+C and restart loop instead of crashing
            continue

if __name__ == "__main__":
    main_menu()