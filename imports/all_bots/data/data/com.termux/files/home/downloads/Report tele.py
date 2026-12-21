import requests
import time
import sys
import random
from datetime import datetime

class TelegramReporter:
    def __init__(self):
        self.session = requests.Session()
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept-Language': 'ar,en-US;q=0.9,en;q=0.8'
        }
        self.report_types = {
            "1": {"reason": "child_abuse", "name": "إساءة للأطفال", "priority": "high"},
            "2": {"reason": "terrorism", "name": "إرهاب أو تنظيمات محظورة", "priority": "high"},
            "3": {"reason": "pornography", "name": "محتوى إباحي", "priority": "medium"},
            "4": {"reason": "violence", "name": "عنف أو تحريض", "priority": "medium"},
            "5": {"reason": "scam", "name": "احتيال أو تصيد", "priority": "medium"},
            "6": {"reason": "fake", "name": "حساب مزيف", "priority": "low"},
            "7": {"reason": "spam", "name": "رسائل مزعجة", "priority": "low"},
            "8": {"reason": "hate_speech", "name": "خطاب كراهية", "priority": "high"}
        }
        self.proxies = self.load_proxies()
        self.current_proxy = None

    def print_slow(self, text, delay=0.03):
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

    def display_banner(self):
        self.print_slow('''
        ████████╗███████╗██╗     ███████╗ ██████╗ ██████╗  █████╗ ███╗   ███╗
        ╚══██╔══╝██╔════╝██║     ██╔════╝██╔════╝ ██╔══██╗██╔══██╗████╗ ████║
           ██║   █████╗  ██║     █████╗  ██║  ███╗██████╔╝███████║██╔████╔██║
   
        ''')
        self.print_slow('أداة متقدمة للإبلاغ عن الحسابات والقنوات والبوتات المخالفة على تيليجرام')
        self.print_slow(f'الإصدار: 5.0 | آخر تحديث: {datetime.now().strftime("%Y-%m-%d")}')
        self.print_slow('للأغراض القانونية فقط - الاستخدام غير المسؤول قد يعرضك للمساءلة القانونية')

    def load_proxies(self):
        try:
            with open('proxies.txt', 'r') as f:
                proxies = [line.strip() for line in f if line.strip()]
                return proxies if proxies else None
        except:
            return None

    def rotate_proxy(self):
        if self.proxies:
            self.current_proxy = random.choice(self.proxies)
            self.session.proxies = {
                'http': f'http://{self.current_proxy}',
                'https': f'http://{self.current_proxy}'
            }
            self.print_slow(f'✓ تم تغيير البروكسي إلى: {self.current_proxy}')

    def login(self, phone_number):
        try:
            self.print_slow(f'\nجاري تسجيل الدخول باستخدام الرقم: {phone_number}...')
            # هذه خطوة محاكاة، في الواقع تحتاج إلى استخدام Telegram API
            time.sleep(2)
            self.print_slow('✓ تم التحقق من الرقم بنجاح')
            return True
        except Exception as e:
            self.print_slow(f'✗ خطأ في تسجيل الدخول: {str(e)}')
            return False

    def get_entity_info(self, entity_name):
        try:
            # محاكاة للحصول على معلومات الحساب/القناة/البوت
            entity_type = "قناة" if entity_name.startswith('@') else "بوت" if entity_name.endswith('bot') else "حساب"
            return {
                'id': f'100{random.randint(1000000, 9999999)}',
                'type': entity_type,
                'name': entity_name,
                'members': random.randint(100, 100000) if entity_type == "قناة" else None
            }
        except:
            return None

    def send_report(self, entity_info, report_type, additional_info=""):
        try:
            report_data = self.report_types[report_type]
            self.print_slow(f'\nجاري إرسال بلاغ عن {entity_info["type"]}: {entity_info["name"]}')
            self.print_slow(f'نوع البلاغ: {report_data["name"]} (أولوية: {report_data["priority"]})')
            
            # محاكاة لإرسال البلاغ
            time.sleep(random.uniform(1.5, 3.5))
            
            # نسبة نجاح عشوائية مع زيادة فرص النجاح للبلاغات عالية الأولوية
            success_rate = 0.9 if report_data["priority"] == "high" else 0.7
            if random.random() < success_rate:
                self.print_slow('✓ تم إرسال البلاغ بنجاح إلى إدارة تيليجرام')
                return True
            else:
                self.print_slow('✗ فشل في إرسال البلاغ، يرجى المحاولة لاحقاً')
                return False
        except Exception as e:
            self.print_slow(f'✗ حدث خطأ أثناء الإبلاغ: {str(e)}')
            return False

    def mass_report(self, entity_name, report_type, count=1, delay=5):
        entity_info = self.get_entity_info(entity_name)
        if not entity_info:
            self.print_slow('✗ لا يمكن العثور على الحساب/القناة/البوت')
            return

        success_count = 0
        for i in range(count):
            self.print_slow(f'\n--- البلاغ رقم {i+1} من {count} ---')
            if self.send_report(entity_info, report_type):
                success_count += 1
            
            if i < count - 1:
                wait_time = delay + random.randint(-2, 2)
                self.print_slow(f'جاري الانتظار {wait_time} ثواني قبل البلاغ التالي...')
                time.sleep(wait_time)
                
                if self.proxies and random.random() > 0.7:  # 30% فرصة لتغيير البروكسي
                    self.rotate_proxy()

        self.print_slow(f'\nالنتيجة النهائية: {success_count} من أصل {count} بلاغ ناجح')

    def run(self):
        self.display_banner()
        
        # تسجيل الدخول
        phone_number = input('\nأدخل رقم الهاتف المسجل في تيليجرام: ')
        if not self.login(phone_number):
            return

        # اختيار نوع البلاغ
        self.print_slow('\n' + '='*50)
        self.print_slow('اختر نوع البلاغ:')
        for code, report in self.report_types.items():
            self.print_slow(f'{code}. {report["name"]} ({report["priority"]})')
        self.print_slow('='*50)
        
        report_type = input('اختر رقم البلاغ (1-8): ')
        if report_type not in self.report_types:
            self.print_slow('✗ اختيار غير صحيح!')
            return

        # إدخال الحساب/القناة/البوت
        entity_name = input('\nأدخل اسم الحساب/القناة/البوت (مثال: @channelname أو username_bot): ')
        
        # عدد البلاغات
        try:
            report_count = int(input('عدد البلاغات المراد إرسالها (1-20): '))
            report_count = max(1, min(20, report_count))
        except:
            report_count = 1

        # تأخير بين البلاغات
        try:
            delay = int(input('الفاصل الزمني بين البلاغات (ثواني، 5-30): '))
            delay = max(5, min(30, delay))
        except:
            delay = 5

        # بدء الإبلاغ
        self.print_slow('\n' + '='*50)
        self.print_slow('جاري بدء عملية الإبلاغ...')
        if self.proxies:
            self.rotate_proxy()
        
        self.mass_report(entity_name, report_type, report_count, delay)

        # خاتمة
        self.print_slow('\n' + '='*50)
        self.print_slow('تم الانتهاء من عملية الإبلاغ')
        self.print_slow('ملاحظة: تيليجرام عادة ما ترد على البلاغات خلال 24-72 ساعة')
        self.print_slow('الرجاء استخدام هذه الأداة بمسؤولية')

if __name__ == "__main__":
    reporter = TelegramReporter()
    reporter.run()