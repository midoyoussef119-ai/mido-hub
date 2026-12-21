import json

data = {
    "title": "أفضل 10 أدوات مجانية لاختبار الاختراق",
    "source": "Black Duck",
    "published_at": "2026-09-23",
    "disclaimer": "لأغراض تعليمية وتقييمية مُصرّح بها فقط ضمن نطاق واضح وموافقة رسمية.",
    "tools": [
        {"id": 1, "name": "Nmap", "category": "ماسح الشبكة والمنافذ"},
        {"id": 2, "name": "Burp Suite", "category": "اختبار الويب وواجهات API"},
        {"id": 3, "name": "Metasploit Framework", "category": "إطار عمل الاستغلال"},
        {"id": 4, "name": "Wireshark", "category": "محلل بروتوكولات الشبكة"},
        {"id": 5, "name": "sqlmap", "category": "اختبار حقن SQL"},
        {"id": 6, "name": "Nikto", "category": "ماسح خوادم الويب"},
        {"id": 7, "name": "John the Ripper", "category": "اختبار كلمات المرور"},
        {"id": 8, "name": "Aircrack-ng", "category": "أمن الشبكات اللاسلكية"},
        {"id": 9, "name": "BloodHound Community Edition", "category": "أمان الهوية وActive Directory"},
        {"id": 10, "name": "Kali Linux", "category": "بيئة اختبار الاختراق"},
    ],
}

with open("tools.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("SAVED tools.json")
