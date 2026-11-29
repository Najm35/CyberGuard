# استيراد دالة اكتشاف الملفات
from scanner import scan_folder

# استيراد دالة حساب بصمات الملفات
from integrity import calculate_files_hashes

# استيراد وظائف إدارة قواعد البيانات
from database import (
    save_baseline,
    load_baseline,
    compare_files
)

# استيراد وظيفة إنشاء التقارير
from reporter import generate_report

# استيراد نظام تسجيل الأحداث
from logger import get_logger


# إنشاء كائن تسجيل الأحداث
logger = get_logger()


# طباعة واجهة البرنامج
print("=" * 50)
print("       CyberGuard Security Tool")
print("=" * 50)


# طلب مسار المجلد من المستخدم
folder = input("\nEnter folder path: ").strip()


try:

    # تسجيل بداية الفحص
    logger.info(f"Scan started: {folder}")

    # اكتشاف الملفات داخل المجلد
    discovered_files = scan_folder(folder)

    # حساب بصمات الملفات المكتشفة
    current_data = calculate_files_hashes(discovered_files)

    # عرض عدد الملفات المكتشفة
    print(f"\n[+] Files discovered: {len(discovered_files)}")

    # عرض عدد البصمات المحسوبة بنجاح
    print(f"[+] Hashes calculated: {len(current_data)}")

    # تسجيل عدد الملفات
    logger.info(f"Files discovered: {len(discovered_files)}")
    logger.info(f"Hashes calculated: {len(current_data)}")

    # تحميل Baseline الخاصة بهذا المجلد
    old_data = load_baseline(folder)

    # التحقق من وجود Baseline سابقة
    if old_data is None:

        # حفظ البصمات لأول مرة
        save_baseline(current_data, folder)

        # إنشاء قائمة تغييرات فارغة
        changes = {
            "NEW": [],
            "MODIFIED": [],
            "DELETED": []
        }

        # تسجيل إنشاء Baseline
        logger.info("Initial baseline created")

        # عرض رسالة نجاح
        print("\n[+] Initial scan completed.")
        print("[+] Baseline created.")

    else:

        # مقارنة البصمات القديمة بالجديدة
        changes = compare_files(old_data, current_data)

        # طباعة عنوان التقرير
        print("\n========== SECURITY REPORT ==========")

        # حساب إجمالي التغييرات
        total_changes = sum(
            len(files) for files in changes.values()
        )

        # عرض أنواع التغييرات
        for category, files in changes.items():

            # عرض اسم نوع التغيير
            print(f"\n[{category}]")

            # التحقق من وجود ملفات ضمن هذا النوع
            if files:

                # عرض الملفات المتغيرة
                for filename in files:

                    # طباعة اسم الملف
                    print(" -", filename)

                    # تسجيل التغيير
                    logger.warning(f"{category}: {filename}")

            else:

                # عرض عدم وجود تغييرات
                print(" No changes detected.")

        # التحقق من وجود تغييرات
        if total_changes > 0:

            # طلب موافقة المستخدم على تحديث Baseline
            answer = input(
                "\nUpdate baseline? (yes/no): "
            ).strip().lower()

            # تحديث Baseline عند الموافقة
            if answer == "yes":

                # حفظ البصمات الجديدة
                save_baseline(current_data, folder)

                # تسجيل التحديث
                logger.info("Baseline updated")

            else:

                # الحفاظ على Baseline السابقة
                logger.info("Baseline update declined")

                # إبلاغ المستخدم
                print("[+] Original baseline preserved.")

        else:

            # تسجيل عدم وجود تغييرات
            logger.info("No changes detected")

    # إنشاء التقرير الأمني
    report_file = generate_report(
        folder,
        len(current_data),
        changes
    )

    # تسجيل إنشاء التقرير
    logger.info(f"Report generated: {report_file}")

    # تسجيل اكتمال الفحص
    logger.info("Scan completed successfully")


# معالجة أخطاء المسارات والملفات
except (ValueError, OSError) as error:

    # تسجيل الخطأ
    logger.error(str(error))

    # عرضه للمستخدم
    print("[ERROR]", error)


# معالجة الأخطاء غير المتوقعة
except Exception as error:

    # تسجيل تفاصيل الخطأ
    logger.exception(f"Unexpected error: {error}")

    # عرض رسالة الخطأ
    print("[ERROR] Unexpected error:", error)