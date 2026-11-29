# استيراد مكتبة تسجيل الأحداث
import logging

# استيراد مكتبة التعامل مع المسارات
from pathlib import Path
from paths import LOGS_DIR

# تحديد مجلد السجلات
#LOG_DIR = Path(__file__).parent / "logs"

# إنشاء مجلد السجلات تلقائياً
#LOG_DIR.mkdir(exist_ok=True)
LOG_DIR = LOGS_DIR
# تحديد مسار ملف السجل
LOG_FILE = LOG_DIR / "cyberguard.log"


# إنشاء دالة إعداد نظام التسجيل
def get_logger(name="CyberGuard"):

    # إنشاء كائن التسجيل
    logger = logging.getLogger(name)

    # تحديد مستوى التسجيل
    logger.setLevel(logging.INFO)

    # منع تكرار معالجات التسجيل
    if not logger.handlers:

        # تحديد تنسيق الرسائل
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        # إنشاء معالج حفظ السجلات
        file_handler = logging.FileHandler(
            LOG_FILE,
            encoding="utf-8"
        )

        # تطبيق التنسيق
        file_handler.setFormatter(formatter)

        # إضافة معالج الملف
        logger.addHandler(file_handler)

        # إنشاء معالج عرض السجلات
        console_handler = logging.StreamHandler()

        # تطبيق التنسيق
        console_handler.setFormatter(formatter)

        # إضافة معالج العرض
        logger.addHandler(console_handler)

    # إرجاع كائن التسجيل
    return logger