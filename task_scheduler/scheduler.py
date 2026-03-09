import schedule
import time
import threading
import logging

class TaskScheduler:
    def __init__(self):
        self.running = False
        self.scheduler_thread = None

    def start_background_scheduler(self):
        """Runs the schedule loop in a separate thread so it doesn't freeze the GUI."""
        if not self.running:
            self.running = True
            self.scheduler_thread = threading.Thread(target=self._run_loop, daemon=True)
            self.scheduler_thread.start()
            logging.info("Task Scheduler: Background thread started.")

    def _run_loop(self):
        while self.running:
            schedule.run_pending()
            time.sleep(1)

    def stop_scheduler(self):
        self.running = False
        logging.info("Task Scheduler: Stopped.")

    def schedule_daily_report(self, time_str, job_function):
        """Schedules a daily task (e.g., '14:30')"""
        schedule.every().day.at(time_str).do(job_function)
        logging.info(f"Task Scheduler: Scheduled daily job at {time_str}")

    def schedule_interval_task(self, minutes, job_function):
        """Schedules a task to run every X minutes"""
        schedule.every(minutes).minutes.do(job_function)
        logging.info(f"Task Scheduler: Scheduled interval job every {minutes} minutes")