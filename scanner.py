# استيراد مكتبة os للتعامل مع المجلدات والملفات
import os

# استيراد Path للتعامل مع المسارات والتحقق منها
from pathlib import Path


# تعريف دالة لفحص المجلد واكتشاف الملفات الموجودة بداخله
def scan_folder(folder_path):

    # تحويل المسار الذي أدخله المستخدم إلى كائن Path
    folder = Path(folder_path)

    # التأكد من أن المسار موجود وأنه مجلد بالفعل
    if not folder.is_dir():
        raise ValueError("المسار غير صحيح أو ليس مجلداً")

    # إنشاء قائمة لتخزين مسارات الملفات التي سيتم اكتشافها
    discovered_files = []

    # المرور على المجلد وجميع المجلدات الفرعية الموجودة بداخله
    for current_path, directories, files in os.walk(folder, onerror=lambda error: None):

        # المرور على أسماء الملفات داخل المجلد الحالي
        for file_name in files:

            # تكوين المسار الكامل للملف
            file_path = Path(current_path) / file_name

            # التأكد من أن العنصر ملف عادي وليس رابطاً رمزياً
            if file_path.is_file() and not file_path.is_symlink():

                # إضافة مسار الملف إلى القائمة
                discovered_files.append(file_path)

    # إرجاع قائمة الملفات التي تم اكتشافها
    return discovered_files

    # تنفيذ الاختبار عند تشغيل هذا الملف مباشرة
if __name__ == "__main__":

    # طلب مسار المجلد من المستخدم
    folder_path = input("أدخل مسار المجلد المراد فحصه: ")

    try:
        # استدعاء دالة اكتشاف الملفات
        files = scan_folder(folder_path)

        # عرض عدد الملفات التي تم اكتشافها
        print(f"\nعدد الملفات المكتشفة: {len(files)}")

        # عرض مسارات الملفات
        for file in files:
            print(file)

    except ValueError as error:
        # عرض رسالة عند إدخال مسار غير صحيح
        print(f"[ERROR] {error}")
        # استيراد دالة اكتشاف الملفات
from scanner import scan_folder

# استيراد دالة حساب بصمات الملفات
from integrity import calculate_files_hashes


# تنفيذ الاختبار عند تشغيل الملف مباشرة
if __name__ == "__main__":

    # طلب مسار المجلد من المستخدم
    folder_path = input("أدخل مسار المجلد: ")

    try:
        # اكتشاف الملفات داخل المجلد
        files = scan_folder(folder_path)

        # حساب بصمات الملفات المكتشفة
        hashes = calculate_files_hashes(files)

        # عرض عدد الملفات المكتشفة
        print(f"\nعدد الملفات المكتشفة: {len(files)}")

        # عرض عدد البصمات المحسوبة بنجاح
        print(f"عدد البصمات المحسوبة: {len(hashes)}")

        # عرض مسار كل ملف وبصمته
        for file_path, file_hash in hashes.items():
            print(f"\nالملف: {file_path}")
            print(f"SHA-256: {file_hash}")

    except ValueError as error:
        # عرض الخطأ عند إدخال مسار غير صحيح
        print(f"[ERROR] {error}")