import threading
import webbrowser
import tkinter as tk
import sys
import ctypes

from pathlib import Path
from queue import Queue, Empty
from tkinter import ttk, filedialog, messagebox

from core import run_scan

# ==========================================
# مسار موارد البرنامج والأيقونة
# ==========================================

def resource_path(filename):
    """الحصول على مسار المورد أثناء التطوير أو بعد بناء EXE."""
    if getattr(sys, "frozen", False):
        base_path = Path(getattr(sys, "_MEIPASS", Path(sys.executable).parent))
    else:
        base_path = Path(__file__).resolve().parent

    return base_path / filename

# ==========================================
# ألوان الواجهة
# ==========================================

BG = "#081426"
PANEL = "#10223A"
PANEL_LIGHT = "#193653"
ACCENT = "#00BFFF"
TEXT = "#EAF2FF"
MUTED = "#91A4BD"
GREEN = "#32D583"
RED = "#FF647C"
ORANGE = "#FFB454"

DEVELOPER_EMAIL = "njm033472@gmail.com"

# ==========================================
# جعل ويندوز يعرض أيقونة البرنامج في الشريط
# يجب أن يكون قبل إنشاء النافذة
# ==========================================

try:
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
        "CyberGuard.FileIntegrityMonitor"
    )
except Exception:
    pass

# ==========================================
# إعداد النافذة الرئيسية
# ==========================================

root = tk.Tk()

root.title("CyberGuard | File Integrity Monitor")
root.geometry("1050x700")
root.minsize(850, 600)
root.configure(bg=BG)

# إخفاء النافذة الرئيسية أثناء شاشة الترحيب
root.withdraw()

# تحميل أيقونة CyberGuard (أعلى يسار النافذة وشريط المهام)
icon_path = resource_path("cyberguard.ico")
if icon_path.exists():
    try:
        root.iconbitmap(str(icon_path))
    except tk.TclError as error:
        print("Icon load error:", error)
else:
    print("Icon not found:", icon_path)

# ==========================================
# إعداد أنماط عناصر الواجهة
# ==========================================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Cyber.TButton",
    font=("Arial", 11, "bold"),
    padding=10,
    background=ACCENT,
    foreground="#07111F",
    borderwidth=0,
)

style.map("Cyber.TButton", background=[("active", "#69E8FF")])

style.configure(
    "Secondary.TButton",
    font=("Arial", 10),
    padding=9,
    background=PANEL_LIGHT,
    foreground=TEXT,
    borderwidth=0,
)

style.configure(
    "Cyber.TEntry",
    fieldbackground=PANEL_LIGHT,
    foreground=TEXT,
    insertcolor=TEXT,
    padding=10,
)

style.configure(
    "Cyber.Treeview",
    background=PANEL,
    foreground=TEXT,
    fieldbackground=PANEL,
    rowheight=30,
    font=("Arial", 10),
    borderwidth=0,
)

style.configure(
    "Cyber.Treeview.Heading",
    background=PANEL_LIGHT,
    foreground=ACCENT,
    font=("Arial", 10, "bold"),
    padding=9,
)

style.configure(
    "Cyber.Horizontal.TProgressbar",
    troughcolor=PANEL_LIGHT,
    background=ACCENT,
    thickness=8,
)

# ==========================================
# شاشة الترحيب
# ==========================================

def show_splash(parent, duration=2500):
    """عرض شاشة ترحيب قصيرة ثم إغلاقها."""

    splash = tk.Toplevel(parent)
    splash.overrideredirect(True)
    splash.configure(bg=BG)

    width, height = 480, 280
    screen_w = splash.winfo_screenwidth()
    screen_h = splash.winfo_screenheight()
    x = (screen_w - width) // 2
    y = (screen_h - height) // 2
    splash.geometry(f"{width}x{height}+{x}+{y}")

    frame = tk.Frame(
        splash,
        bg=PANEL,
        highlightthickness=1,
        highlightbackground=ACCENT,
    )
    frame.pack(fill="both", expand=True, padx=2, pady=2)

    tk.Label(
        frame,
        text="CyberGuard",
        font=("Arial", 30, "bold"),
        fg=ACCENT,
        bg=PANEL,
    ).pack(pady=(60, 5))

    tk.Label(
        frame,
        text="FILE INTEGRITY MONITORING SYSTEM",
        font=("Arial", 9, "bold"),
        fg=MUTED,
        bg=PANEL,
    ).pack()

    tk.Label(
        frame,
        text="Loading...",
        font=("Arial", 9),
        fg=GREEN,
        bg=PANEL,
    ).pack(pady=(25, 10))

    bar = ttk.Progressbar(
        frame,
        mode="indeterminate",
        style="Cyber.Horizontal.TProgressbar",
    )
    bar.pack(fill="x", padx=40)
    bar.start(10)

    splash.lift()
    splash.update()

    splash.after(duration, splash.destroy)

# ==========================================
# المتغيرات المشتركة
# ==========================================

folder_path_var = tk.StringVar()
status_var = tk.StringVar(
    value="System ready - Waiting for target folder"
)

files_count_var = tk.StringVar(value="0")
new_count_var = tk.StringVar(value="0")
modified_count_var = tk.StringVar(value="0")
deleted_count_var = tk.StringVar(value="0")

result_summary_var = tk.StringVar(
    value="No scan has been performed yet."
)

result_queue = Queue()

# ==========================================
# تذييل النافذة
# ==========================================

footer = tk.Frame(root, bg=BG)
footer.pack(side="bottom", pady=(0, 10))

tk.Label(
    footer,
    text="CyberGuard | Developer Contact: ",
    font=("Arial", 9),
    fg=MUTED,
    bg=BG,
).pack(side="left")

email_label = tk.Label(
    footer,
    text=DEVELOPER_EMAIL,
    font=("Arial", 9, "underline"),
    fg=ACCENT,
    bg=BG,
    cursor="hand2",
)

email_label.pack(side="left")

email_label.bind(
    "<Button-1>",
    lambda event: webbrowser.open(f"mailto:{DEVELOPER_EMAIL}"),
)

# ==========================================
# الإطار الرئيسي
# ==========================================

main_frame = tk.Frame(root, bg=BG)
main_frame.pack(fill="both", expand=True, padx=25, pady=20)

# ==========================================
# القسم العلوي
# ==========================================

header = tk.Frame(main_frame, bg=BG)
header.pack(fill="x", pady=(0, 20))

tk.Label(
    header,
    text="CyberGuard",
    font=("Arial", 27, "bold"),
    fg=ACCENT,
    bg=BG,
    justify="center",
).pack(side="top")

tk.Label(
    header,
    text="FILE INTEGRITY MONITORING SYSTEM",
    font=("Arial", 10, "bold"),
    fg=MUTED,
    bg=BG,
    justify="center",
).pack(side="top", pady=(4, 0))

# ==========================================
# اختيار مجلد الفحص
# ==========================================

folder_panel = tk.Frame(
    main_frame,
    bg=PANEL,
    padx=18,
    pady=18,
)

folder_panel.pack(fill="x", pady=(0, 15))

tk.Label(
    folder_panel,
    text="SCAN TARGET",
    font=("Arial", 11, "bold"),
    fg=ACCENT,
    bg=PANEL,
).pack(anchor="w", pady=(0, 12))

folder_row = tk.Frame(folder_panel, bg=PANEL)
folder_row.pack(fill="x")

folder_entry = ttk.Entry(
    folder_row,
    textvariable=folder_path_var,
    style="Cyber.TEntry",
    state="readonly",
)

folder_entry.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 10),
)

def choose_folder():
    """فتح نافذة اختيار المجلد."""
    selected_folder = filedialog.askdirectory(
        title="Select Folder to Scan"
    )

    if selected_folder:
        folder_path_var.set(selected_folder)
        status_var.set("Folder selected - Ready to scan")

browse_button = ttk.Button(
    folder_row,
    text="Browse Folder",
    style="Secondary.TButton",
    command=choose_folder,
)

browse_button.pack(side="right")

# ==========================================
# أزرار التحكم
# ==========================================

control_panel = tk.Frame(main_frame, bg=BG)
control_panel.pack(fill="x", pady=(0, 15))

scan_button = ttk.Button(
    control_panel,
    text="START SCAN",
    style="Cyber.TButton",
    command=lambda: start_scan(),
)

scan_button.pack(side="left")

def set_buttons_state(enabled):
    """تفعيل أو تعطيل الأزرار."""
    state = "!disabled" if enabled else "disabled"

    scan_button.state([state])
    browse_button.state([state])

# ==========================================
# حالة النظام
# ==========================================

status_panel = tk.Frame(
    main_frame,
    bg=PANEL,
    padx=15,
    pady=12,
)

status_panel.pack(fill="x", pady=(0, 15))

tk.Label(
    status_panel,
    text="SYSTEM STATUS",
    font=("Arial", 9, "bold"),
    fg=ACCENT,
    bg=PANEL,
).pack(anchor="w")

tk.Label(
    status_panel,
    textvariable=status_var,
    font=("Arial", 10),
    fg=GREEN,
    bg=PANEL,
).pack(anchor="w", pady=(5, 0))

# ==========================================
# الإحصائيات
# ==========================================

stats_panel = tk.Frame(main_frame, bg=BG)
stats_panel.pack(fill="x", pady=(0, 15))

def create_stat_card(parent, title, variable, color):
    """إنشاء بطاقة إحصائية."""
    card = tk.Frame(
        parent,
        bg=PANEL,
        padx=15,
        pady=13,
    )

    card.pack(
        side="left",
        fill="both",
        expand=True,
        padx=5,
    )

    tk.Label(
        card,
        text=title,
        font=("Arial", 9, "bold"),
        fg=MUTED,
        bg=PANEL,
    ).pack(anchor="w")

    tk.Label(
        card,
        textvariable=variable,
        font=("Arial", 23, "bold"),
        fg=color,
        bg=PANEL,
    ).pack(anchor="w", pady=(5, 0))

create_stat_card(stats_panel, "SCANNED FILES", files_count_var, ACCENT)
create_stat_card(stats_panel, "NEW FILES", new_count_var, GREEN)
create_stat_card(stats_panel, "MODIFIED FILES", modified_count_var, ORANGE)
create_stat_card(stats_panel, "DELETED FILES", deleted_count_var, RED)

# ==========================================
# نتائج الفحص
# ==========================================

results_panel = tk.Frame(
    main_frame,
    bg=PANEL,
    padx=15,
    pady=15,
)

results_panel.pack(fill="both", expand=True)

tk.Label(
    results_panel,
    text="SCAN RESULTS",
    font=("Arial", 11, "bold"),
    fg=ACCENT,
    bg=PANEL,
).pack(anchor="w", pady=(0, 12))

table_frame = tk.Frame(results_panel, bg=PANEL)
table_frame.pack(fill="both", expand=True)

results_table = ttk.Treeview(
    table_frame,
    columns=("type", "file"),
    show="headings",
    style="Cyber.Treeview",
)

results_table.heading("type", text="CHANGE TYPE")
results_table.heading("file", text="FILE PATH")

results_table.column("type", width=150, anchor="center")
results_table.column("file", width=650, anchor="w")

results_table.pack(side="left", fill="both", expand=True)

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=results_table.yview,
)

results_table.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")

# ==========================================
# ملخص النتائج
# ==========================================

tk.Label(
    main_frame,
    textvariable=result_summary_var,
    font=("Arial", 9),
    fg=MUTED,
    bg=BG,
).pack(anchor="w", pady=(10, 0))

# ==========================================
# شريط التقدم
# ==========================================

progress_bar = ttk.Progressbar(
    main_frame,
    mode="indeterminate",
    style="Cyber.Horizontal.TProgressbar",
)

progress_bar.pack(fill="x", pady=(10, 0))

# ==========================================
# بدء عملية الفحص
# ==========================================

def start_scan():
    """بدء الفحص في خيط مستقل."""

    folder = folder_path_var.get()

    if not folder:
        messagebox.showwarning(
            "CyberGuard",
            "Please select a folder before scanning.",
        )
        return

    status_var.set("Scanning in progress...")

    result_summary_var.set(
        "Please wait while CyberGuard scans your files."
    )

    results_table.delete(*results_table.get_children())

    for var in (
        files_count_var,
        new_count_var,
        modified_count_var,
        deleted_count_var,
    ):
        var.set("0")

    set_buttons_state(False)
    progress_bar.start(10)

    def scan_worker():
        """تنفيذ الفحص في الخلفية."""
        try:
            result = run_scan(folder)
            result_queue.put(("success", result))

        except Exception as error:
            result_queue.put(("error", str(error)))

    threading.Thread(
        target=scan_worker,
        daemon=True,
    ).start()

# ==========================================
# عرض نتائج الفحص
# ==========================================

def show_success(result):
    """عرض نتائج الفحص الناجح."""

    changes = result["changes"]

    files_count_var.set(str(result["scanned_count"]))
    new_count_var.set(str(len(changes["NEW"])))
    modified_count_var.set(str(len(changes["MODIFIED"])))
    deleted_count_var.set(str(len(changes["DELETED"])))

    for change_type in ("NEW", "MODIFIED", "DELETED"):
        for filename in changes[change_type]:
            results_table.insert(
                "",
                "end",
                values=(change_type, filename),
            )

    if result["is_initial_baseline"]:
        status_var.set("Initial baseline created successfully")
    else:
        status_var.set("Scan completed successfully")

    result_summary_var.set(
        f"Report saved: {result['report_file']}"
    )

# ==========================================
# معالجة نتائج الفحص
# ==========================================

def process_scan_results():
    """معالجة نتائج الفحص في الخيط الرئيسي."""

    try:
        result_type, result = result_queue.get_nowait()

    except Empty:
        pass

    else:
        progress_bar.stop()
        set_buttons_state(True)

        if result_type == "success":
            try:
                show_success(result)

            except (KeyError, TypeError) as error:
                status_var.set("Invalid scan result")

                messagebox.showerror(
                    "Result Error",
                    str(error),
                )

        else:
            status_var.set("Scan failed")

            messagebox.showerror(
                "Scan Error",
                result,
            )

    root.after(150, process_scan_results)

# ==========================================
# تشغيل التطبيق
# ==========================================

if __name__ == "__main__":
    show_splash(root, duration=2500)

    # إظهار النافذة الرئيسية بعد انتهاء الترحيب
    root.after(2500, root.deiconify)
    root.after(150, process_scan_results)
    root.mainloop()
