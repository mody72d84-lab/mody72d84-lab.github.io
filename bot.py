
import os
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes
from dotenv import load_dotenv

load_dotenv()

# هذا هو رابط تطبيق الويب الخاص بك
WEB_APP_URL = "https://mody72d84-lab.github.io"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE ):
    """
    يعرض رسالة ترحيب مع زر لفتح تطبيق الويب
    """
    # إنشاء زر يفتح تطبيق الويب
    web_app_button = KeyboardButton("🚀 فتح التطبيق 🚀", web_app=WebAppInfo(url=WEB_APP_URL))
    
    # إنشاء لوحة المفاتيح
    reply_markup = ReplyKeyboardMarkup(
        [[web_app_button]],
        resize_keyboard=True
    )
    
    await update.message.reply_text(
        "أهلاً بك في بوت الربح بالذكاء الاصطناعي!\n\n"
        "اضغط على الزر أدناه لبدء جمع النقاط وإدارة حسابك.",
        reply_markup=reply_markup
    )

def main():
    TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    if not TOKEN:
        print("خطأ: لم يتم العثور على مفتاح البوت!")
        return

    application = Application.builder().token(TOKEN).build()

    # إضافة معالج أمر /start فقط
    application.add_handler(CommandHandler("start", start))

    print(">>> البوت يعمل الآن (بإصدار تطبيق الويب)...")
    application.run_polling()

if __name__ == "__main__":
    main()

