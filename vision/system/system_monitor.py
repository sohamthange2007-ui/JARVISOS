import psutil

def get_system_status():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    battery = psutil.sensors_battery()

    if battery:
        battery_percent = battery.percent
    else:
        battery_percent = "N/A"

    return {
        "CPU": cpu,
        "RAM": ram,
        "Disk": disk,
        "Battery": battery_percent
    }


if __name__ == "__main__":
    print(get_system_status())