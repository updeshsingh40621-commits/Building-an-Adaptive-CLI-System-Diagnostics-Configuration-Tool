import platform
import socket
import psutil
import shutil

def system_info():
    print("\nOperating System :", platform.system())
    print("OS Version       :", platform.version())
    print("Machine          :", platform.machine())
    print("Processor        :", platform.processor())
    print("Hostname         :", socket.gethostname())

def cpu_memory():
    print("\nCPU Usage:", psutil.cpu_percent(interval=1), "%")
    print("Memory Usage:", psutil.virtual_memory().percent, "%")

def disk_usage():
    total, used, free = shutil.disk_usage("/")
    print("\nTotal Disk:", round(total/(1024**3),2), "GB")
    print("Used Disk :", round(used/(1024**3),2), "GB")
    print("Free Disk :", round(free/(1024**3),2), "GB")

while True:
    print("\n===== SYSTEM DIAGNOSTIC TOOL =====")
    print("1. System Information")
    print("2. CPU & Memory")
    print("3. Disk Usage")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        system_info()

    elif choice == "2":
        cpu_memory()

    elif choice == "3":
        disk_usage()

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid Choice")
        