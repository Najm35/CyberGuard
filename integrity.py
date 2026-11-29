# استيراد مكتبة hashlib لحساب البصمات الرقمية
import hashlib


# تعريف دالة لحساب بصمة SHA-256 لملف واحد
def calculate_hash(file_path):

    # إنشاء كائن SHA-256
    sha256 = hashlib.sha256()

    try:
        # فتح الملف بوضع القراءة الثنائية
        with open(file_path, "rb") as file:

            # قراءة الملف على أجزاء لتقليل استهلاك الذاكرة
            for chunk in iter(lambda: file.read(4096), b""):

                # تحديث البصمة بالجزء المقروء
                sha256.update(chunk)

        # إرجاع البصمة النهائية
        return sha256.hexdigest()

    except OSError as error:

        # تسجيل رسالة الخطأ عند تعذر قراءة الملف
        print(f"[ERROR] {error}")

        # إرجاع None عند فشل الحساب
        return None


# تعريف دالة لحساب بصمات مجموعة من الملفات
def calculate_files_hashes(file_paths):

    # إنشاء قاموس لتخزين مسارات الملفات وبصماتها
    results = {}

    # المرور على جميع مسارات الملفات المكتشفة
    for file_path in file_paths:

        # حساب بصمة الملف الحالي
        file_hash = calculate_hash(file_path)

        # التأكد من نجاح حساب البصمة
        if file_hash:

            # تخزين المسار والبصمة داخل القاموس
            results[str(file_path)] = file_hash

    # إرجاع نتائج البصمات
    return results