import json  # استيراد مكتبة JSON للتعامل مع البيانات وحفظها
from pathlib import Path  # استيراد Path للتعامل مع الملفات والمجلدات
from datetime import datetime  # استيراد datetime للحصول على التاريخ والوقت
from paths import REPORTS_DIR

def generate_report(folder, scanned_files, changes):  # تعريف دالة إنشاء التقرير واستقبال بيانات الفحص

   # report_dir = Path("reports")  # تحديد مجلد حفظ التقارير
   # report_dir.mkdir(exist_ok=True)  # إنشاء المجلد إذا لم يكن موجوداً

    timestamp = datetime.now().strftime(  # الحصول على الوقت الحالي وتحويله إلى نص
        "%Y-%m-%d_%H-%M-%S"  # تحديد تنسيق التاريخ والوقت لتسمية التقرير
    )

    report = {  # إنشاء قاموس يحتوي على بيانات التقرير
        "tool": "CyberGuard",  # تسجيل اسم الأداة
        "scan_time": datetime.now().isoformat(),  # تسجيل وقت الفحص
        "scanned_folder": str(folder),  # تسجيل مسار المجلد الذي تم فحصه
        "scanned_files": scanned_files,  # تسجيل عدد الملفات التي تم فحصها
        "security_changes": changes  # تسجيل التغييرات المكتشفة
    }
    report_file = REPORTS_DIR / f"report_{timestamp}.json"
     #report_file = report_dir / f"report_{timestamp}.json"  # تحديد اسم ومسار ملف التقرير
    
    with open(report_file, "w", encoding="utf-8") as file:  # فتح الملف للكتابة باستخدام ترميز UTF-8
        json.dump(report, file, indent=4)  # تحويل القاموس إلى JSON وحفظه بتنسيق مرتب

    print(f"\n[+] Report saved: {report_file}")  # عرض رسالة تؤكد حفظ التقرير

    return report_file  # إعادة مسار التقرير بعد إنشائه