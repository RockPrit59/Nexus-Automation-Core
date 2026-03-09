import os
from pathlib import Path

# Identify the base directory where your project lives
BASE_DIR = Path(__file__).resolve().parent

# Define system folders
LOGS_DIR = os.path.join(BASE_DIR, 'logs')
CONFIGS_DIR = os.path.join(BASE_DIR, 'configs')

# Create the logs folder immediately if it doesn't exist
os.makedirs(LOGS_DIR, exist_ok=True)

# --- MODULE 1: FILE ORGANIZER SETTINGS ---
# For safety while testing, we will use local folders inside your project
# rather than your actual computer's Downloads folder.
WATCH_DIRECTORY = os.path.join(BASE_DIR, "test_downloads")
ORGANIZED_DIRECTORY = os.path.join(BASE_DIR, "test_organized")

# Dictionary mapping folder names to file extensions
FILE_CATEGORIES = {
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.csv', '.pptx'],
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.svg'],
    'Videos': ['.mp4', '.avi', '.mov', '.mkv'],
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
    'Code': ['.py', '.js', '.html', '.css', '.json']
}

# --- SYSTEM LOGGING SETTINGS ---
LOG_FILE = os.path.join(LOGS_DIR, 'automation_suite.log')
# --- MODULE 3: EMAIL SETTINGS ---
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
# Replace these with your real details later when you want to send real emails
# --- MODULE 3: EMAIL SETTINGS ---
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "your_email@gmail.com" 
APP_PASSWORD = "your_app_password"    
RECEIVER_EMAIL = "receiver@gmail.com"
# --- MODULE 4: SYSTEM MONITOR SETTINGS ---
# The suite will alert you if your system exceeds these percentages
CPU_THRESHOLD = 85.0
RAM_THRESHOLD = 85.0
DISK_THRESHOLD = 90.0
# --- MODULE 5: PROXY SETTINGS ---
# Note: These are placeholders. In a real scenario, you'd buy a list of rotating proxies.
PROXY_LIST = [
    "http://103.155.217.225:8080",
    "http://165.22.81.33:80",
    "http://8.210.83.33:80"
]