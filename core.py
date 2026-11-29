# استيراد وظيفة اكتشاف الملفات داخل المجلد
from scanner import scan_folder

# استيراد وظيفة حساب بصمات SHA-256
from integrity import calculate_files_hashes

# استيراد وظائف حفظ وتحميل ومقارنة Baseline
from database import save_baseline, load_baseline, compare_files

# استيراد وظيفة إنشاء التقرير
from reporter import generate_report

# استيراد نظام تسجيل الأحداث
from logger import get_logger


# إنشاء كائن تسجيل خاص بالمشروع
logger = get_logger()


# تعريف الوظيفة الرئيسية لتنفيذ الفحص
def run_scan(folder_path, update_baseline=False):

    # تسجيل بداية عملية الفحص
    logger.info("Starting scan: %s", folder_path)

    # اكتشاف الملفات الموجودة داخل المجلد
    discovered_files = scan_folder(folder_path)

    # حساب بصمة SHA-256 لكل ملف
    current_data = calculate_files_hashes(discovered_files)

    # تحميل Baseline السابقة الخاصة بالمجلد
    old_data = load_baseline(folder_path)

    # تحديد ما إذا كان هذا أول فحص للمجلد
    is_initial_baseline = old_data is None

    # إذا لم توجد Baseline سابقة
    if is_initial_baseline:

        # إنشاء Baseline أولية
        save_baseline(current_data, folder_path)

        # لا توجد تغييرات للمقارنة في الفحص الأول
        changes = {"NEW": [], "MODIFIED": [], "DELETED": []}

    else:

        # مقارنة البصمات الحالية بالبصمات السابقة
        changes = compare_files(old_data, current_data)

        # تحديث Baseline فقط إذا وافق المستخدم
        if update_baseline and any(changes.values()):

            # حفظ البصمات الجديدة
            save_baseline(current_data, folder_path)

    # إنشاء تقرير JSON لنتائج الفحص
    report_file = generate_report(
        folder_path,
        len(current_data),
        changes
    )

    # تسجيل اكتمال الفحص
    logger.info("Scan completed: %s", folder_path)

    # إعادة النتائج إلى الواجهة الرسومية
    return {
        "changes": changes,
        "scanned_count": len(discovered_files),
        "hash_count": len(current_data),
        "report_file": report_file,
        "is_initial_baseline": is_initial_baseline
    }