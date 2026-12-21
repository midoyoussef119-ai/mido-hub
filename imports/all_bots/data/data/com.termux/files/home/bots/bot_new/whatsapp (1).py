import smtplib
import time
import sys
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from random import randint
import re

def print_slow(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.03)
    print()

def display_banner():
    print_slow('''
    ███████╗
    ''')

    print_slow('أداة الإبلاغ الرسمية عن أرقام واتساب المخالفة')
    print_slow('الإصدار: 2.0 | للاستخدام القانوني فقط')

def validate_phone_number(phone):
    """تحقق من صحة رقم الهاتف"""
    pattern = r'^\+\d{8,15}$'
    if not re.match(pattern, phone):
        print_slow('❌ رقم الهاتف غير صحيح. يجب أن يبدأ بـ + ويحتوي على 8-15 رقم')
        return False
    return True

def validate_email(email):
    """تحقق من صحة البريد الإلكتروني"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        print_slow('❌ البريد الإلكتروني غير صحيح')
        return False
    return True

def send_report_email(sender_email, sender_password, phone, report_type, additional_info):
    """إرسال بلاغ رسمي عبر البريد الإلكتروني"""
    try:
        # إعداد رسالة البريد الإلكتروني
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = 'support@whatsapp.com'  # البريد الرسمي لدعم واتساب
        msg['Subject'] = 'بلاغ عن رقم واتساب مخالف'
        
        report_types = {
            "1": "رسائل مزعجة أو ترويجية",
            "2": "احتيال أو نصب",
            "3": "إساءة أو تهديد",
            "4": "حساب وهمي أو انتحال شخصية",
            "5": "خطاب كراهية أو تمييز"
        }
        
        body = f"""
        تفاصيل البلاغ:
        - رقم الهاتف المبلغ عنه: {phone}
        - نوع البلاغ: {report_types.get(report_type, 'غير محدد')}
        - معلومات إضافية: {additional_info}
        - مرسل البلاغ: {sender_email}
        - تاريخ البلاغ: {time.strftime("%Y-%m-%d %H:%M:%S")}
        
        يرجى التحقيق في هذا البلاغ واتخاذ الإجراء المناسب.
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        # إرسال البريد عبر SMTP
        with smtplib.SMTP('smtp.gmail.com', 587) as server:  # يمكن تغيير إعدادات SMTP حسب مزود البريد
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)
            
        return True
        
    except Exception as e:
        print_slow(f'❌ خطأ في إرسال البريد: {str(e)}')
        return False

def main():
    display_banner()
    
    print('\n' + '='*50)
    print_slow('متطلبات التشغيل:')
    print_slow('1. بريد إلكتروني فعال (يفضل Gmail)')
    print_slow('2. تفعيل خيار "تطبيقات أقل أماناً" في إعدادات البريد')
    print_slow('3. معرفة الرقم المستهدف (بمفتاح الدولة)')
    print('='*50)
    
    # بيانات المرسل
    print('\n' + '='*50)
    print_slow('البيانات المطلوبة لإرسال البلاغ:')
    
    while True:
        sender_email = input('بريدك الإلكتروني (لإرسال البلاغ): ')
        if validate_email(sender_email):
            break
    
    sender_password = input('كلمة مرور البريد الإلكتروني (لن يتم تخزينها): ')
    
    # اختيار نوع البلاغ
    print('\n' + '='*50)
    print_slow('اختر نوع البلاغ:')
    print('1. رسائل مزعجة أو ترويجية')
    print('2. احتيال أو نصب')
    print('3. إساءة أو تهديد')
    print('4. حساب وهمي أو انتحال شخصية')
    print('5. خطاب كراهية أو تمييز')
    print('='*50)
    
    while True:
        report_type = input('اختر رقم البلاغ (1-5): ')
        if report_type in ['1', '2', '3', '4', '5']:
            break
        print_slow('❌ الرجاء اختيار رقم بين 1 و 5')
    
    # رقم الهاتف للإبلاغ عنه
    while True:
        phone_number = input('رقم الهاتف للإبلاغ عنه (بمفتاح الدولة مثل +96650XXXXXXX): ')
        if validate_phone_number(phone_number):
            break
    
    # معلومات إضافية
    additional_info = input('معلومات إضافية (اختياري): ') or 'لا توجد معلومات إضافية'
    
    # تأكيد الإرسال
    print('\n' + '='*50)
    print_slow('تفاصيل البلاغ:')
    print(f'المرسل: {sender_email}')
    print(f'الرقم المبلغ عنه: {phone_number}')
    print(f'نوع البلاغ: {report_type}')
    print(f'معلومات إضافية: {additional_info}')
    print('='*50)
    
    confirm = input('هل تريد إرسال البلاغ الآن؟ (نعم/لا): ').strip().lower()
    if confirm not in ['نعم', 'yes', 'y']:
        print_slow('تم إلغاء عملية الإرسال')
        return
    
    # إرسال البلاغ
    print_slow('\nجاري إرسال البلاغ الرسمي إلى واتساب...')
    
    if send_report_email(sender_email, sender_password, phone_number, report_type, additional_info):
        print_slow('✅ تم إرسال البلاغ بنجاح إلى support@whatsapp.com')
        print_slow('سيتم مراجعة بلاغك خلال 3-5 أيام عمل')
    else:
        print_slow('❌ فشل في إرسال البلاغ، يرجى المحاولة لاحقاً')
    
    print('\n' + '='*50)
    print_slow('تنويهات قانونية:')
    print_slow('1. الإبلاغ الكاذب قد يعرضك للمساءلة القانونية')
    print_slow('2. سيتم تسجيل عنوان IP الخاص بك مع البلاغ')
    print_slow('3. هذه الأداة للاستخدام القانوني فقط')

if __name__ == "__main__":
    main()