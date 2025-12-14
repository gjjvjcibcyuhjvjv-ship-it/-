#!/usr/bin/env python3
"""
بوت تليجرام ذكي شامل
يستخدم الذكاء الاصطناعي للمساعدة في إنشاء حسابات وبناء تطبيقات ومواقع
"""

import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
    CallbackQueryHandler
)
from google.generativeai import GenerativeModel
from google.generativeai.types import GenerationConfig
from dotenv import load_dotenv

# تحميل المتغيرات البيئية
load_dotenv()

# إعداد السجل
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# تهيئة OpenAI
import google.generativeai as genai

genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
model = genai.GenerativeModel('gemini-1.5-flash')

# قائمة الأوامر المتاحة
COMMANDS = {
    'start': 'عرض قائمة الأوامر المتاحة',
    'help': 'عرض مساعدة البوت',
    'create_account': 'إنشاء حساب (جيميل، فيسبوك، تويتر، إلخ)',
    'build_app': 'بناء تطبيق (ويب، موبايل، ديسك توب)',
    'build_website': 'بناء موقع ويب',
    'code_help': 'مساعدة في البرمجة',
    'learn': 'تعلم موضوع معين',
    'info': 'معلومات عامة',
}

def get_main_menu():
    """إنشاء قائمة رئيسية للبوت"""
    keyboard = [
        [
            InlineKeyboardButton("إنشاء حساب", callback_data='create_account'),
            InlineKeyboardButton("بناء تطبيق", callback_data='build_app'),
        ],
        [
            InlineKeyboardButton("بناء موقع", callback_data='build_website'),
            InlineKeyboardButton("مساعدة برمجية", callback_data='code_help'),
        ],
        [
            InlineKeyboardButton("تعلم", callback_data='learn'),
            InlineKeyboardButton("معلومات", callback_data='info'),
        ],
        [
            InlineKeyboardButton("مساعدة", callback_data='help'),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)

def get_account_types():
    """قائمة أنواع الحسابات"""
    keyboard = [
        [InlineKeyboardButton("جيميل", callback_data='account_gmail')],
        [InlineKeyboardButton("فيسبوك", callback_data='account_facebook')],
        [InlineKeyboardButton("تويتر", callback_data='account_twitter')],
        [InlineKeyboardButton("لينكد إن", callback_data='account_linkedin')],
        [InlineKeyboardButton("GitHub", callback_data='account_github')],
        [InlineKeyboardButton("‹ رجوع", callback_data='main_menu')],
    ]
    return InlineKeyboardMarkup(keyboard)

def get_app_types():
    """قائمة أنواع التطبيقات"""
    keyboard = [
        [InlineKeyboardButton("تطبيق ويب", callback_data='app_web')],
        [InlineKeyboardButton("تطبيق موبايل", callback_data='app_mobile')],
        [InlineKeyboardButton("تطبيق ديسك توب", callback_data='app_desktop')],
        [InlineKeyboardButton("‹ رجوع", callback_data='main_menu')],
    ]
    return InlineKeyboardMarkup(keyboard)

def get_website_types():
    """قائمة أنواع المواقع"""
    keyboard = [
        [InlineKeyboardButton("موقع شخصي", callback_data='website_personal')],
        [InlineKeyboardButton("مدونة", callback_data='website_blog')],
        [InlineKeyboardButton("متجر إلكتروني", callback_data='website_shop')],
        [InlineKeyboardButton("بوابة", callback_data='website_portal')],
        [InlineKeyboardButton("‹ رجوع", callback_data='main_menu')],
    ]
    return InlineKeyboardMarkup(keyboard)

def get_code_languages():
    """قائمة لغات البرمجة"""
    keyboard = [
        [InlineKeyboardButton("Python", callback_data='lang_python')],
        [InlineKeyboardButton("JavaScript", callback_data='lang_javascript')],
        [InlineKeyboardButton("Java", callback_data='lang_java')],
        [InlineKeyboardButton("C++", callback_data='lang_cpp')],
        [InlineKeyboardButton("PHP", callback_data='lang_php')],
        [InlineKeyboardButton("‹ رجوع", callback_data='main_menu')],
    ]
    return InlineKeyboardMarkup(keyboard)

def get_learning_topics():
    """قائمة المواضيع التعليمية"""
    keyboard = [
        [InlineKeyboardButton("برمجة", callback_data='topic_programming')],
        [InlineKeyboardButton("تصميم", callback_data='topic_design')],
        [InlineKeyboardButton("تسويق", callback_data='topic_marketing')],
        [InlineKeyboardButton("أعمال", callback_data='topic_business')],
        [InlineKeyboardButton("‹ رجوع", callback_data='main_menu')],
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """الرد على أمر /start"""
    user = update.effective_user
    welcome_message = f"""
🤖 مرحباً {user.first_name}! 

أنا بوتك الذكي الشامل 🎯

يمكنني مساعدتك في:
• إنشاء حسابات على مختلف المنصات
• بناء تطبيقات ويب وموبايل
• تصميم مواقع إلكترونية
• مساعدة في البرمجة والتطوير
• تعلم مواضيع جديدة

اختر ما تحتاجه من القائمة أدناه 👇
"""
    
    await update.message.reply_text(
        welcome_message,
        reply_markup=get_main_menu(),
        parse_mode='Markdown'
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """عرض مساعدة البوت"""
    help_text = """
📚 قائمة الأوامر المتاحة:

/start - عرض القائمة الرئيسية
/help - عرض هذه المساعدة

**الميزات الرئيسية:**

1. **إنشاء حسابات**
   - جيميل
   - فيسبوك
   - تويتر
   - لينكد إن
   - GitHub

2. **بناء تطبيقات**
   - تطبيقات ويب
   - تطبيقات موبايل
   - تطبيقات ديسك توب

3. **بناء مواقع**
   - مواقع شخصية
   - مدونات
   - متاجر إلكترونية
   - بوابات ويب

4. **مساعدة برمجية**
   - Python
   - JavaScript
   - Java
   - C++
   - PHP

5. **تعلم**
   - برمجة
   - تصميم
   - تسويق
   - أعمال

استخدم الأزرار أدناه للبدء! 👇
"""
    
    await update.message.reply_text(
        help_text,
        reply_markup=get_main_menu(),
        parse_mode='Markdown'
    )

async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """معالجة أزرار القوائم"""
    query = update.callback_query
    await query.answer()
    
    data = query.data
    
    if data == 'main_menu':
        await query.edit_message_text(
            "اختر ما تحتاجه:",
            reply_markup=get_main_menu()
        )
    elif data == 'create_account':
        await query.edit_message_text(
            "اختر نوع الحساب الذي تريد إنشاءه:",
            reply_markup=get_account_types()
        )
    elif data == 'build_app':
        await query.edit_message_text(
            "اختر نوع التطبيق:",
            reply_markup=get_app_types()
        )
    elif data == 'build_website':
        await query.edit_message_text(
            "اختر نوع الموقع:",
            reply_markup=get_website_types()
        )
    elif data == 'code_help':
        await query.edit_message_text(
            "اختر لغة البرمجة:",
            reply_markup=get_code_languages()
        )
    elif data == 'learn':
        await query.edit_message_text(
            "اختر الموضوع الذي تريد تعلمه:",
            reply_markup=get_learning_topics()
        )
    elif data == 'help':
        await query.edit_message_text(
            "استخدم /help للحصول على المساعدة",
            reply_markup=get_main_menu()
        )
    else:
        # معالجة الخيارات الفرعية
        await handle_sub_options(query, data)

def get_topic_description(topic):
    """الحصول على وصف الموضوع"""
    topics = {
        'account_gmail': 'جيميل',
        'account_facebook': 'فيسبوك',
        'account_twitter': 'تويتر',
        'account_linkedin': 'لينكد إن',
        'account_github': 'GitHub',
        'app_web': 'تطبيق ويب',
        'app_mobile': 'تطبيق موبايل',
        'app_desktop': 'تطبيق ديسك توب',
        'website_personal': 'موقع شخصي',
        'website_blog': 'مدونة',
        'website_shop': 'متجر إلكتروني',
        'website_portal': 'بوابة',
        'lang_python': 'Python',
        'lang_javascript': 'JavaScript',
        'lang_java': 'Java',
        'lang_cpp': 'C++',
        'lang_php': 'PHP',
        'topic_programming': 'برمجة',
        'topic_design': 'تصميم',
        'topic_marketing': 'تسويق',
        'topic_business': 'أعمال',
    }
    return topics.get(topic, 'موضوع')

def get_prompt(topic, user_message):
    """إنشاء نص الطلب للذكاء الاصطناعي"""
    prompts = {
        'account': f"قدم دليلاً شاملاً ومفصلاً لإنشاء حساب {user_message}، بما في ذلك الخطوات المفصلة، النصائح، والأخطاء الشائعة لتجنبها.",
        'app': f"قدم دليلاً شاملاً ومفصلاً لبناء {user_message}، بما في ذلك الخطوات المطلوبة، الأدوات الموصى بها، وأفضل الممارسات.",
        'website': f"قدم دليلاً شاملاً ومفصلاً لبناء {user_message}، بما في ذلك الخطوات المطلوبة، الأدوات الموصى بها، وأفضل الممارسات.",
        'code': f"ساعدني في حل مشكلة البرمجة التالية بلغة {user_message}:",
        'learn': f"ساعدني في تعلم {user_message}، قدم شرحاً مفصلاً وشاملاً مع أمثلة عملية.",
    }
    return prompts

async def handle_sub_options(query, data):
    """معالجة الخيارات الفرعية"""
    topic = get_topic_description(data)
    
    # حفظ الموضوع في السياق
    query.user_data['current_topic'] = data
    query.user_data['current_category'] = data.split('_')[0]
    
    await query.edit_message_text(
        f"أنا جاهز لمساعدتك في **{topic}**! 🎯\n\nأرسل لي تفاصيل ما تحتاجه أو اسأل سؤالك.",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("‹ رجوع", callback_data='main_menu')]
        ])
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """معالجة الرسائل النصية"""
    message = update.message.text
    user_data = context.user_data
    
    # التحقق من وجود موضوع محدد
    if 'current_topic' in user_data:
        category = user_data['current_category']
        topic = get_topic_description(user_data['current_topic'])
        
        # إنشاء نص الطلب
        prompt = get_prompt(category, topic)
        full_prompt = f"{prompt[category]} {message}"
        
        # إرسال الرسالة للذكاء الاصطناعي
        await update.message.reply_text("⏳ جاري معالجة طلبك...")
        
        try:
            generation_config = GenerationConfig(
                temperature=0.7,
                max_output_tokens=2000
            )
            
            response = model.generate_content(
                contents=[
                    {"role": "system", "parts": [{"text": "أنت مساعد ذكي ودود يتحدث بالعربية ويقدم إجابات شاملة ومفصلة."}]},
                    {"role": "user", "parts": [{"text": full_prompt}]}
                ],
                generation_config=generation_config
            )
            
            answer = response.text
            
            # إرسال الإجابة
            await update.message.reply_text(answer, parse_mode='Markdown')
            
        except Exception as e:
            logger.error(f"خطأ في معالجة الرسالة: {e}")
            await update.message.reply_text(
                "❌ حدث خطأ أثناء معالجة طلبك. يرجى المحاولة مرة أخرى لاحقاً."
            )
    else:
        # الرد على الرسائل العامة
        await update.message.reply_text(
            "يرجى استخدام الأزرار أدناه لاختيار ما تحتاجه.",
            reply_markup=get_main_menu()
        )

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    """معالجة الأخطاء"""
    logger.error("حدث خطأ", exc_info=context.error)
    
    if isinstance(update, Update) and update.effective_message:
        await update.effective_message.reply_text(
            "❌ حدث خطأ أثناء معالجة طلبك. يرجى المحاولة مرة أخرى."
        )

async def main():
    """الدالة الرئيسية لتشغيل البوت"""
    # الحصول على توكن البوت
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    
    if not token:
        logger.error("لم يتم تعيين TELEGRAM_BOT_TOKEN في ملف .env")
        return
    
    # إنشاء التطبيق
    application = Application.builder().token(token).build()
    
    # إضافة المعالجات
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(handle_callback))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # معالجة الأخطاء
    application.add_error_handler(error_handler)
    
    logger.info("البوت جاهز للتشغيل...")
    
    # تشغيل البوت
    await application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())
