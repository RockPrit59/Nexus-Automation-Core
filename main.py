import os
import logging
import argparse
import customtkinter as ctk
import config
from gui.app import AutomationGUI
from system_monitor.monitor import SystemMonitor

# Setup Global Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.FileHandler(config.LOG_FILE), logging.StreamHandler()]
)

def run_cli_mode():
    print("\n" + "="*40 + "\n🤖 AUTOMATION SUITE: CLI MODE ACTIVE\n" + "="*40)
    monitor = SystemMonitor()
    metrics = monitor.get_system_metrics()
    alerts = monitor.check_alerts(metrics)
    
    print(f"\n🖥️ CPU: {metrics['cpu_percent']}% | RAM: {metrics['ram_percent']}% | DISK: {metrics['disk_percent']}%")
    if alerts: print("🚨 ALERTS:\n" + "\n".join([f"  - {a}" for a in alerts]))
    else: print("✅ System Healthy")
    print("\n👉 Run without '--cli' for the full GUI.\n" + "="*40 + "\n")

def main():
    os.makedirs(config.WATCH_DIRECTORY, exist_ok=True)
    os.makedirs(config.ORGANIZED_DIRECTORY, exist_ok=True)
    
    parser = argparse.ArgumentParser(description="Automation Suite")
    parser.add_argument('--cli', action='store_true', help="Run in CLI mode")
    args = parser.parse_args()

    if args.cli:
        logging.info("Starting Automation Suite in CLI Mode...")
        run_cli_mode()
    else:
        logging.info("Starting Automation Suite in GUI Mode...")
        
        # 🎨 FUTURISTIC ENGINE ENGAGED
        ctk.set_appearance_mode("dark")  # Modes: system (default), light, dark
        ctk.set_default_color_theme("blue")  # Themes: blue (default), dark-blue, green
        
        root = ctk.CTk()
        app = AutomationGUI(root)
        root.mainloop()

if __name__ == "__main__":
    main()