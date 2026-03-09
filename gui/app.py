import os
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
from PIL import Image
import config
import time

from file_organizer.organizer import start_organizer
from web_scraper.scraper import WebScraper
from email_automation.sender import EmailSender
from system_monitor.monitor import SystemMonitor
from utils.exporter import DataExporter
from task_scheduler.scheduler import TaskScheduler

class AutomationGUI:
    def __init__(self, root):
        self.root = root
        self.root.title(" Nexus Automation Core")
        self.root.geometry("1000x750")
        
        self.scraper = WebScraper()
        self.emailer = EmailSender()
        self.monitor = SystemMonitor()
        self.scheduler = TaskScheduler()
        self.organizer_observer = None
        self.scheduler.start_background_scheduler()

        # 🌌 1. LOAD BACKGROUND
        try:
            self.bg_image = ctk.CTkImage(Image.open("assets/bg.jpg"), size=(1000, 750))
            self.bg_label = ctk.CTkLabel(self.root, text="", image=self.bg_image)
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception:
            self.bg_label = self.root

        # 🎨 2. LOAD HIGH-RES ICONS
        try:
            self.icon_cpu = ctk.CTkImage(Image.open("assets/cpu.png"), size=(30, 30))
            self.icon_ram = ctk.CTkImage(Image.open("assets/ram.png"), size=(30, 30))
            self.icon_disk = ctk.CTkImage(Image.open("assets/disk.png"), size=(30, 30))
        except Exception:
            pass

        # 🚀 3. THE HUD STYLING TRICK
        # Instead of failing at transparency, we make deliberate, sleek Sci-Fi panels
        HUD_BG_COLOR = "#0b0c10"  # Deep, almost black terminal color
        NEON_BORDER = "#00e5ff"   # Cyberpunk Cyan glow

        # Top Navigation Panel
        self.nav_frame = ctk.CTkFrame(self.bg_label, fg_color=HUD_BG_COLOR, 
                                      border_width=2, border_color=NEON_BORDER, corner_radius=20)
        self.nav_frame.place(relx=0.5, y=50, anchor="center")

        # Main Content Panel
        self.content_frame = ctk.CTkFrame(self.bg_label, fg_color=HUD_BG_COLOR, 
                                          border_width=2, border_color="#1f2833", corner_radius=20)
        self.content_frame.place(relx=0.5, y=90, relwidth=0.85, relheight=0.80, anchor="n")

        # Create the top menu buttons
        tabs = ["Monitor", "Organizer", "Scraper", "Scheduler", "Workflow"]
        for t in tabs:
            ctk.CTkButton(self.nav_frame, text=t, width=120, height=35, corner_radius=15,
                          fg_color="transparent", hover_color="#1f538d", text_color=NEON_BORDER, font=("Roboto", 14, "bold"),
                          command=lambda name=t: self.switch_tab(name)).pack(side="left", padx=5, pady=5)

        self.switch_tab("Monitor")

    def switch_tab(self, tab_name):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        if tab_name == "Monitor": self.create_monitor_ui(self.content_frame)
        elif tab_name == "Organizer": self.create_organizer_ui(self.content_frame)
        elif tab_name == "Scraper": self.create_scraper_ui(self.content_frame)
        elif tab_name == "Scheduler": self.create_scheduler_ui(self.content_frame)
        elif tab_name == "Workflow": self.create_workflow_ui(self.content_frame)

    # --- UI: MONITOR ---
    def create_monitor_ui(self, parent):
        self.lbl_cpu = ctk.CTkLabel(parent, text=" CPU Core Loading...", image=getattr(self, 'icon_cpu', None), compound="left", font=("Roboto", 22, "bold"), text_color="#00e5ff")
        self.lbl_cpu.pack(pady=20)
        
        self.lbl_ram = ctk.CTkLabel(parent, text=" Memory Loading...", image=getattr(self, 'icon_ram', None), compound="left", font=("Roboto", 22, "bold"), text_color="#ff007f")
        self.lbl_ram.pack(pady=20)
        
        self.lbl_disk = ctk.CTkLabel(parent, text=" Storage Loading...", image=getattr(self, 'icon_disk', None), compound="left", font=("Roboto", 22, "bold"), text_color="#39ff14")
        self.lbl_disk.pack(pady=20)
        
        self.lbl_alerts = ctk.CTkLabel(parent, text="", font=("Roboto", 16), text_color="#f39c12")
        self.lbl_alerts.pack(pady=10)

        ctk.CTkButton(parent, text="🔄 Refresh Diagnostics", corner_radius=8, font=("Roboto", 14), fg_color="#8e44ad", hover_color="#9b59b6", command=self.update_monitor).pack(pady=20)
        
        export_frame = ctk.CTkFrame(parent, fg_color="transparent")
        export_frame.pack(pady=10)
        ctk.CTkButton(export_frame, text="💾 Export CSV", fg_color="#11998e", hover_color="#38ef7d", command=lambda: self.export_data('csv')).pack(side='left', padx=10)
        ctk.CTkButton(export_frame, text="📄 Export JSON", fg_color="#00C9FF", hover_color="#92FE9D", command=lambda: self.export_data('json')).pack(side='left', padx=10)
        
        self.update_monitor()

    def update_monitor(self):
        if not hasattr(self, 'lbl_cpu') or not self.lbl_cpu.winfo_exists(): return
        m = self.monitor.get_system_metrics()
        alerts = self.monitor.check_alerts(m)
        self.current_metrics = m
        self.lbl_cpu.configure(text=f"  Core Usage: {m['cpu_percent']}%")
        self.lbl_ram.configure(text=f"  Memory Allocation: {m['ram_percent']}%")
        self.lbl_disk.configure(text=f"  Storage Capacity: {m['disk_percent']}%")
        self.lbl_alerts.configure(text="🚨 ALERTS DETECTED:\n" + "\n".join(alerts) if alerts else "✅ System Health: OPTIMAL")

    def export_data(self, format_type):
        filepath = DataExporter.export_to_csv(self.current_metrics, 'system_report.csv') if format_type == 'csv' else DataExporter.export_to_json(self.current_metrics, 'system_report.json')
        if filepath: messagebox.showinfo("Export Success", f"Data secured at:\n{filepath}")

    # --- UI: ORGANIZER ---
    def create_organizer_ui(self, parent):
        ctk.CTkLabel(parent, text=" Autonomous Sorting", font=("Roboto", 30, "bold"), text_color="#f1c40f").pack(pady=40)
        ctk.CTkLabel(parent, text=f"Monitoring Directory:\n{config.WATCH_DIRECTORY}", font=("Roboto", 16), text_color="#bdc3c7").pack(pady=10)
        self.btn_org = ctk.CTkButton(parent, text="▶️ ENGAGE ORGANIZER", font=("Roboto", 18, "bold"), height=55, fg_color="#e67e22", hover_color="#d35400", command=self.start_organizer_gui)
        self.btn_org.pack(pady=40)
        if self.organizer_observer: self.btn_org.configure(text="✅ ORGANIZER ACTIVE", fg_color="#2ecc71", state="disabled")

    def start_organizer_gui(self):
        if not self.organizer_observer:
            self.organizer_observer = start_organizer()
            self.btn_org.configure(text="✅ ORGANIZER ACTIVE", fg_color="#2ecc71", hover_color="#27ae60", state="disabled")

    # --- UI: SCRAPER ---
    def create_scraper_ui(self, parent):
        ctk.CTkLabel(parent, text=" Target Uplink URL:", font=("Roboto", 20, "bold"), text_color="#3498db").pack(pady=20)
        self.url_entry = ctk.CTkEntry(parent, width=600, height=50, corner_radius=12, font=("Roboto", 16), fg_color="#121212", border_color="#3498db")
        self.url_entry.insert(0, "https://news.ycombinator.com")
        self.url_entry.pack(pady=10)
        ctk.CTkButton(parent, text="⚡ INITIATE EXTRACTION", fg_color="#e74c3c", hover_color="#c0392b", height=45, font=("Roboto", 16, "bold"), command=self.run_scrape).pack(pady=20)
        self.txt_scrape = ctk.CTkTextbox(parent, width=750, height=300, corner_radius=12, font=("Consolas", 15), fg_color="#050505", text_color="#00ff00", border_width=1, border_color="#00ff00")
        self.txt_scrape.pack(pady=10)

    def run_scrape(self):
        self.txt_scrape.delete(1.0, tk.END)
        self.txt_scrape.insert(tk.END, "> Establishing secure connection...\n")
        self.root.update()
        results = self.scraper.scrape_page(self.url_entry.get())
        self.txt_scrape.delete(1.0, tk.END)
        for k, v in results.items(): self.txt_scrape.insert(tk.END, f"{k.upper()}:\n{v}\n\n")

    # --- UI: SCHEDULER ---
    def create_scheduler_ui(self, parent):
        ctk.CTkLabel(parent, text=" Background Chron-Jobs", font=("Roboto", 30, "bold"), text_color="#9b59b6").pack(pady=50)
        ctk.CTkButton(parent, text="⏱️ Auto-Health Check (1 Min)", width=400, height=60, fg_color="#1abc9c", hover_color="#16a085", font=("Roboto", 16, "bold"), command=lambda: self.scheduler.schedule_interval_task(1, self.bg_health)).pack(pady=20)
        ctk.CTkButton(parent, text="🌅 Morning Scrape & Email (08:00 AM)", width=400, height=60, fg_color="#f39c12", hover_color="#e67e22", font=("Roboto", 16, "bold"), command=lambda: self.scheduler.schedule_daily_report("08:00", self.bg_scrape)).pack(pady=20)

    def bg_health(self): self.monitor.check_alerts(self.monitor.get_system_metrics())
    def bg_scrape(self): self.emailer.send_report("Scheduled Scrape", str(self.scraper.scrape_page("https://news.ycombinator.com")))

    # --- UI: WORKFLOW DESIGNER ---
    def create_workflow_ui(self, parent):
        ctk.CTkLabel(parent, text=" Sequence Designer", font=("Roboto", 28, "bold"), text_color="#e84393").pack(pady=30)
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(pady=10)
        
        self.list_tasks = tk.Listbox(frame, height=7, width=30, font=('Roboto', 14), bg="#050505", fg="#00d2d3", selectbackground="#1f538d", relief="flat", highlightbackground="#e84393", highlightthickness=1)
        for t in ["🖥️ Check System Health", "🌐 Scrape Target Website", "💾 Export JSON Report", "📧 Send Email Alert"]: self.list_tasks.insert(tk.END, t)
        self.list_tasks.grid(row=0, column=0, padx=20)
        
        ctk.CTkButton(frame, text="Add ➡️", width=90, height=40, fg_color="#0984e3", hover_color="#74b9ff", command=self.add_to_workflow).grid(row=0, column=1, padx=10)
        
        self.list_workflow = tk.Listbox(frame, height=7, width=30, font=('Roboto', 14), bg="#050505", fg="#fdcb6e", selectbackground="#1f538d", relief="flat", highlightbackground="#e84393", highlightthickness=1)
        self.list_workflow.grid(row=0, column=2, padx=20)
        
        controls = ctk.CTkFrame(parent, fg_color="transparent")
        controls.pack(pady=30)
        ctk.CTkButton(controls, text="🗑️ Clear", width=130, height=45, fg_color="#d63031", hover_color="#ff7675", command=lambda: self.list_workflow.delete(0, tk.END)).pack(side='left', padx=10)
        ctk.CTkButton(controls, text="🚀 EXECUTE SEQUENCE", width=220, height=45, font=("Roboto", 16, "bold"), fg_color="#00b894", hover_color="#55efc4", command=self.execute_workflow).pack(side='left', padx=10)
        
        self.lbl_wf_status = ctk.CTkLabel(parent, text="Status: Awaiting Commands", font=("Roboto", 16), text_color="#b2bec3")
        self.lbl_wf_status.pack(pady=10)

    def add_to_workflow(self):
        selection = self.list_tasks.curselection()
        if selection: self.list_workflow.insert(tk.END, self.list_tasks.get(selection[0]))

    def execute_workflow(self):
        sequence = self.list_workflow.get(0, tk.END)
        if not sequence: return messagebox.showwarning("Empty", "Add tasks first!")
        self.lbl_wf_status.configure(text="Status: EXECUTING...", text_color="#fdcb6e")
        self.root.update()
        try:
            for task in sequence:
                if "System" in task: self.current_metrics = self.monitor.get_system_metrics()
                elif "Scrape" in task: self.scrape_data = self.scraper.scrape_page("https://news.ycombinator.com")
                elif "Export" in task: DataExporter.export_to_json(self.current_metrics, 'workflow_report.json')
                elif "Email" in task: self.emailer.send_report("Workflow Executed", "Workflow completed!")
                time.sleep(1)
            self.lbl_wf_status.configure(text="Status: SEQUENCE SUCCESSFUL ✅", text_color="#00b894")
        except Exception:
            self.lbl_wf_status.configure(text=f"Status: ERROR ❌", text_color="#d63031")