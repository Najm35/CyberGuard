import sys
from pathlib import Path

# المجلد الأساسي للمشروع أو البرنامج التنفيذي

if getattr(sys, "frozen", False):
 BASE_DIR = Path(sys.executable).resolve().parent
else:
 BASE_DIR = Path(__file__).resolve().parent

# مجلدات بيانات CyberGuard

BASELINES_DIR = BASE_DIR / "baselines"
REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = BASE_DIR / "logs"

# المجلدات تلقائياً إذا لم تكن موجودة

for directory in (BASELINES_DIR, REPORTS_DIR, LOGS_DIR):
  directory.mkdir(parents=True, exist_ok=True)