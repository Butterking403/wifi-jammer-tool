import os
import platform
import subprocess
from colorama import Fore, Style, init

init(autoreset=True)

def clear_screen():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

def print_banner():
    clear_screen()
    try:
        with open("banner.txt", "r") as f:
            print(Fore.GREEN + f.read())
    except FileNotFoundError:
        print(Fore.RED + "[!] banner.txt not found!\n")
    print(Fore.CYAN + "Developed by: umairnaseem951@gmail.com")
    print(Fore.YELLOW + "------------------ TOOL CHECKER ------------------\n")

def check_tools():
    tools = ['airmon-ng', 'aireplay-ng', 'iwconfig']
    for tool in tools:
        result = subprocess.call(['where' if platform.system() == "Windows" else 'which', tool],
                                 stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL)
        status = Fore.GREEN + "OK" if result == 0 else Fore.RED + "NOT FOUND"
        print(f"{tool.ljust(15)} : {status}")
    print(Fore.RESET)

def enable_monitor_mode(interface):
    print(Fore.YELLOW + f"\n[*] Enabling monitor mode on {interface}...")
    try:
        subprocess.call(['airmon-ng', 'start', interface])
        print(Fore.GREEN + "[+] Monitor mode enabled.\n")
    except Exception as e:
        print(Fore.RED + f"[!] Failed to enable monitor mode: {str(e)}")

if __name__ == "__main__":
    print_banner()
    check_tools()
    interface = input(Fore.CYAN + "\nEnter your interface name (e.g. wlan0): ")
    enable_monitor_mode(interface)
