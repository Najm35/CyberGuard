# استيراد مكتبة json لحفظ وقراءة البيانات
import json

# استيراد Path للتعامل مع مسارات الملفات والمجلدات
from pathlib import Path

# استيراد hashlib لإنشاء اسم مميز لكل مجلد
import hashlib
from paths import BASELINES_DIR


# تحديد مجلد تخزين قواعد البيانات المرجعية
#BASELINE_DIR = Path("baselines")


# تعريف دالة لإنشاء مسار قاعدة البيانات الخاصة بالمجلد
def get_baseline_path(folder_path):

    # تحويل المسار إلى صيغة موحدة
    folder = str(Path(folder_path).resolve())

    # إنشاء بصمة للمسار حتى يكون لكل مجلد ملف مستقل
    folder_hash = hashlib.sha256(folder.encode("utf-8")).hexdigest()

    # إرجاع مسار ملف قاعدة البيانات
    return BASELINES_DIR / f"{folder_hash}.json"


# تعريف دالة لحفظ البصمات المرجعية
def save_baseline(data, folder_path):

    # تحديد ملف قاعدة البيانات الخاص بالمجلد
    baseline_file = get_baseline_path(folder_path)

    # إنشاء مجلد قواعد البيانات إذا لم يكن موجوداً
    BASELINES_DIR.mkdir(exist_ok=True)

    # فتح ملف قاعدة البيانات للحفظ
    with open(baseline_file, "w", encoding="utf-8") as file:

        # تحويل البيانات إلى JSON وحفظها
        json.dump(data, file, indent=4)

    # عرض رسالة نجاح الحفظ
    print("[+] Baseline saved successfully!")


# تعريف دالة لتحميل البصمات المرجعية
def load_baseline(folder_path):

    # تحديد ملف قاعدة البيانات الخاص بالمجلد
    baseline_file = get_baseline_path(folder_path)

    # التأكد من وجود قاعدة البيانات
    if not baseline_file.exists():
        return None

    # فتح الملف وقراءة البيانات
    with open(baseline_file, "r", encoding="utf-8") as file:

        # إرجاع البيانات المحفوظة
        return json.load(file)


# تعريف دالة لمقارنة البصمات القديمة بالجديدة
def compare_files(old_data, new_data):

    # إنشاء قاموس لتصنيف التغييرات
    changes = {
        "NEW": [],
        "MODIFIED": [],
        "DELETED": []
    }

    # فحص الملفات الحالية
    for filename, new_hash in new_data.items():

        # اكتشاف الملفات الجديدة
        if filename not in old_data:
            changes["NEW"].append(filename)

        # اكتشاف الملفات التي تغير محتواها
        elif old_data[filename] != new_hash:
            changes["MODIFIED"].append(filename)

    # البحث عن الملفات المحذوفة
    for filename in old_data:

        # التأكد من أن الملف لم يعد موجوداً
        if filename not in new_data:
            changes["DELETED"].append(filename)

    # إرجاع نتائج المقارنة
    return changes