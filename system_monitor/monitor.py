import psutil
import logging
import config

class SystemMonitor:
    def __init__(self):
        self.cpu_limit = config.CPU_THRESHOLD
        self.ram_limit = config.RAM_THRESHOLD
        self.disk_limit = config.DISK_THRESHOLD

    def get_system_metrics(self):
        """Collects current system performance metrics."""
        # psutil needs a tiny fraction of a second to measure CPU accurately
        cpu_usage = psutil.cpu_percent(interval=0.5)
        ram = psutil.virtual_memory()
        disk = psutil.disk_usage('/')

        metrics = {
            'cpu_percent': cpu_usage,
            'ram_percent': ram.percent,
            'ram_total_gb': round(ram.total / (1024**3), 2),
            'disk_percent': disk.percent,
            'disk_total_gb': round(disk.total / (1024**3), 2)
        }
        
        logging.info(f"System Monitor: CPU {metrics['cpu_percent']}% | RAM {metrics['ram_percent']}% | Disk {metrics['disk_percent']}%")
        return metrics

    def check_alerts(self, metrics):
        """Checks if any metrics exceed the configured safety thresholds."""
        alerts = []
        if metrics['cpu_percent'] > self.cpu_limit:
            alerts.append(f"⚠️ HIGH CPU USAGE: {metrics['cpu_percent']}%")
        if metrics['ram_percent'] > self.ram_limit:
            alerts.append(f"⚠️ HIGH RAM USAGE: {metrics['ram_percent']}%")
        if metrics['disk_percent'] > self.disk_limit:
            alerts.append(f"⚠️ HIGH DISK USAGE: {metrics['disk_percent']}%")
        
        return alerts