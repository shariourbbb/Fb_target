#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import random
import time
import sys
import os
import platform

# Colors for terminal output
class colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

# Clear screen based on OS
def clear_screen():
    if platform.system() == 'Windows':
        os.system('cls')
    else:
        os.system('clear')

# Display ASCII art
def display_banner():
    print(colors.RED + colors.BOLD + """
    ███████╗ █████╗ ██████╗ ███████╗██████╗ ███████╗ █████╗ ██╗  ██╗
    ██╔════╝██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔════╝██╔══██╗██║ ██╔╝
    █████╗  ███████║██████╔╝█████╗  ██████╔╝███████╗███████║█████╔╝ 
    ██╔══╝  ██╔══██║██╔══██╗██╔══╝  ██╔══██╗╚════██║██╔══██║██╔═██╗ 
    ██║     ██║  ██║██║  ██║███████╗██║  ██║███████║██║  ██║██║  ██╗
    ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝
    """ + colors.END)
    print(colors.CYAN + colors.BOLD + "          [ Facebook Security Assessment Tool v2.0 ]" + colors.END)
    print(colors.YELLOW + "          [!]  [!]" + colors.END)
    print()

# Animated loading with spinner
def animated_load(message, duration=3):
    spinner = ['⣾', '⣽', '⣻', '⢿', '⡿', '⣟', '⣯', '⣷']
    end_time = time.time() + duration
    
    print(colors.BLUE + f"[*] {message}" + colors.END, end='', flush=True)
    
    while time.time() < end_time:
        for frame in spinner:
            print(f"\r[*] {message} {colors.CYAN}{frame}{colors.END}", end='', flush=True)
            time.sleep(0.1)
    
    print(f"\r[*] {message} {colors.GREEN}✓{colors.END}")

# Progress bar with percentage
def progress_bar(message, duration=10):
    print(colors.PURPLE + f"[*] {message}" + colors.END)
    
    for i in range(duration * 10):
        progress = min(100, int((i + 1) * 100 / (duration * 10)))
        bar_length = 30
        filled_length = int(bar_length * progress // 100)
        bar = colors.GREEN + '█' * filled_length + colors.WHITE + '░' * (bar_length - filled_length) + colors.END
        
        # Randomly change colors for visual effect
        color_choice = random.choice([colors.RED, colors.GREEN, colors.YELLOW, colors.BLUE, colors.PURPLE, colors.CYAN])
        status = random.choice(['Decrypting', 'Analyzing', 'Processing', 'Scanning', 'Brute forcing'])
        
        print(f"\r[{bar}] {color_choice}{progress}%{colors.END} - {status}", end='', flush=True)
        time.sleep(0.1)
    
    print()

# Check if running on Termux
def is_termux():
    return os.path.exists('/data/data/com.termux/files/usr')

# Platform-specific optimizations
def platform_check():
    system = platform.system()
    if system == "Windows":
        print(colors.YELLOW + "[!] Running on Windows" + colors.END)
    elif system == "Linux":
        if is_termux():
            print(colors.GREEN + "[+] Running on Termux (Android) - Mobile optimized" + colors.END)
        else:
            print(colors.GREEN + "[+] Running on Linux" + colors.END)
    elif system == "Darwin":
        print(colors.GREEN + "[+] Running on macOS" + colors.END)
    else:
        print(colors.YELLOW + f"[!] Running on {system}" + colors.END)
    
    time.sleep(1)

# Main function
def main():
    clear_screen()
    display_banner()
    
    # Platform check
    platform_check()
    
    # Target information
    target = input(colors.GREEN + "[?] Enter target Facebook URL or username: " + colors.END)
    
    if not target:
        print(colors.RED + "[!] Target cannot be empty!" + colors.END)
        sys.exit(1)
    
    # Start "hacking" process
    print()
    print(colors.PURPLE + colors.BOLD + f"[*] Initializing attack on: {target}" + colors.END)
    time.sleep(1)
    
    animated_load("Bypassing Facebook security protocols", 3)
    animated_load("Intercepting 2FA authentication", 3)
    animated_load("Cracking encryption algorithms", 4)
    
    # Simulate a longer cracking process
    print(colors.RED + "\n[*] Starting password cracking process..." + colors.END)
    print(colors.YELLOW + "[!] Please Wait" + colors.END)
    
    # Show animated progress bars
    progress_bar("Brute force attack", 5)
    progress_bar("Dictionary attack", 5)
    progress_bar("Rainbow table attack", 5)
    
    print("\n")
    print(colors.GREEN + "[+] Successfully bypassed 2FA and cracked password!" + colors.END)
    time.sleep(1)
    print(colors.GREEN + f"[+] Retrieved credentials for: {target}" + colors.END)
    time.sleep(1)
    
    # Generate fake password but don't show it yet
    fake_password = ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*', k=12))
    
    # Display fake results but hide the password
    print()
    print(colors.CYAN + "=" * 60 + colors.END)
    print(colors.BOLD + colors.YELLOW + "          CRACKING SUCCESSFUL!" + colors.END)
    print(colors.CYAN + "=" * 60 + colors.END)
    print(colors.GREEN + f"[+] Target: {target}" + colors.END)
    print(colors.GREEN + "[+] Password: " + colors.RED + "************" + colors.END)
    print(colors.YELLOW + "[!] Token required to reveal password!" + colors.END)
    print(colors.CYAN + "=" * 60 + colors.END)
    
    # Ask for token to reveal password
    reveal_token = input(colors.GREEN + "\n[?] Enter reveal token to show password: " + colors.END)
    
    # Show loading animation before error
    animated_load("Verifying token", 2)
    
    # Always show error regardless of what token is entered
    print(colors.RED + "[!] Error: Token mismatch! Password cannot be revealed." + colors.END)
    print(colors.RED + "[!] Please contact https://t.me/HackerMeta on Telegram for support" + colors.END)
    
    # Warning message and contact information
    print()
    print(colors.CYAN + "=" * 60 + colors.END)
    print(colors.RED + colors.BOLD + "[!] WARNING: Educational tool only!" + colors.END)
    print(colors.RED + "[!] Unauthorized access to computer systems is illegal!" + colors.END)
    print(colors.RED + "[!] The creator is not responsible for any misuse of this tool!" + colors.END)
    print(colors.YELLOW + "[!] For support contact: Telegram @HackerMeta" + colors.END)
    print(colors.CYAN + "=" * 60 + colors.END)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(colors.RED + "\n[!] Operation cancelled by user" + colors.END)
        sys.exit(0)