# 🤖 Comprehensive Automation Suite

## 📋 Project Overview
This project is a fully integrated Python automation suite designed to improve productivity. It features a Tkinter GUI and a Command-Line Interface (CLI) that manages file organization, web scraping, system monitoring, email automation, and task scheduling.

## 🛠️ Features Included
* **File Organizer:** Auto-categorizes files with pattern matching and duplicate timestamp handling using `watchdog`.
* **Web Scraper:** Features user-agent rotation (`fake-useragent`) to avoid detection and extracts HTML data using `BeautifulSoup`.
* **System Monitor:** Tracks real-time CPU, RAM, and Disk usage with alert thresholds using `psutil`.
* **Email Automation:** Sends HTML-templated simulated reports via SMTP.
* **Data Export:** Exports metrics to CSV and JSON formats.
* **Task Scheduler:** Background cron-like scheduling using `schedule`.

## ⚙️ Setup Instructions
1. Install Python 3.9 or higher.
2. Create a virtual environment: `python -m venv venv`
3. Activate the environment.
4. Install dependencies: `pip install -r requirements.txt`

## 🚀 Usage Guide
* **To run the full Graphical User Interface (GUI):**
  `python main.py`
* **To run the Command-Line Interface (CLI):**
  `python main.py --cli`
* **To run the Automated Tests:**
  `python -m unittest tests/test_modules.py`