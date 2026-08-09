import psutil

def get_system_status():
    battery = psutil.sensors_battery()

    return {
        "CPU": psutil.cpu_percent(interval=1),
        "RAM": psutil.virtual_memory().percent,
        "Disk": psutil.disk_usage("C:\\").percent,
        "Battery": battery.percent if battery else "N/A"
    }

if __name__ == "__main__":
    print(get_system_status())