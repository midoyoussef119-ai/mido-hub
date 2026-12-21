import os, json, re

base = os.path.expanduser("~/mido-hub")
imp_dir = os.path.join(base, "imports")

useful = []
all_count = 0
if os.path.isdir(imp_dir):
    for root, _, files in os.walk(imp_dir):
        for f in sorted(files):
            if f == "manifest.json":
                continue
            all_count += 1
            fl = f.lower()
            if ".bak" in fl or fl.endswith((".tmp", ".log", ".db", ".sqlite")):
                continue
            ext = os.path.splitext(f)[1].lower()
            if ext in (".py", ".js", ".sh", ".html", ".json", ".md", ".txt"):
                rel = os.path.relpath(os.path.join(root, f), base).replace("\\", "/")
                useful.append({"name": f, "path": rel, "ext": ext})

data_json = json.dumps(useful[:200], ensure_ascii=False).replace("</", "<\\/")

sections = [
    ("courses", "قسم الكورسات والبرمجة", "b-amber", True, [
        ("كورس بايثون (Python)", "url:https://docs.python.org/3/tutorial/"),
        ("كورس جافاسكريبت", "url:https://developer.mozilla.org/en-US/docs/Web/JavaScript"),
        ("تطوير الويب HTML/CSS", "url:https://developer.mozilla.org/en-US/docs/Web/HTML"),
        ("قواعد البيانات SQL", "url:https://www.w3schools.com/sql/"),
        ("CS50 برمجة شاملة", "url:https://cs50.harvard.edu/"),
        ("freeCodeCamp", "url:https://www.freecodecamp.org/"),
    ]),
    ("dev_tips", "برمجيات، مصطلحات وحماية الأجهزة", "b-cyan", False, [
        ("مصطلحات البرمجة (MDN)", "url:https://developer.mozilla.org/en-US/docs/Glossary"),
        ("نصائح في البرمجة", "url:https://google.github.io/styleguide/"),
        ("كيف تعرف هاتفك مخترق", "url:https://support.google.com/accounts/answer/6204874"),
        ("حماية الهاتف (CISA)", "url:https://www.cisa.gov/news-events/news/mobile-device-security-tips"),
        ("تحليل البرمجيات دفاعياً", "url:https://attack.mitre.org/matrices/enterprise/"),
        ("فحص الأوامر والبيئة", "cmd:termux-info && python3 --version"),
    ]),
    ("darkweb_edu", "الإنترنت المظلم (توعية ومفاهيم)", "b-purple", False, [
        ("Tor Project الرسمي", "url:https://www.torproject.org/"),
        ("توثيق متصفح Tor", "url:https://tb-manual.torproject.org/"),
        ("مفاهيم البيتكوين", "url:https://bitcoin.org/en/how-it-works"),
        ("الفرق بين Web/Deep/Dark", "url:https://www.eff.org/"),
    ]),
    ("cyber", "تعلم الأمن السيبراني والقرصنة الأخلاقية", "b-red", False, [
        ("PortSwigger Academy", "url:https://portswigger.net/web-security"),
        ("TryHackMe", "url:https://tryhackme.com/"),
        ("Hack The Box", "url:https://www.hackthebox.com/"),
        ("OWASP Top 10", "url:https://owasp.org/www-project-top-ten/"),
        ("MITRE ATT&CK", "url:https://attack.mitre.org/"),
        ("HackerOne Hacktivity", "url:https://hackerone.com/hacktivity"),
    ]),
    ("kali", "كالي لينكس وTermux (دفاعي)", "b-purple", False, [
        ("تثبيت proot-distro", "cmd:pkg install -y proot-distro"),
        ("تثبيت Kali", "cmd:proot-distro install kali"),
        ("الدخول إلى Kali", "cmd:proot-distro login kali"),
        ("Kali Docs", "url:https://www.kali.org/docs/"),
        ("Kali Tools", "url:https://www.kali.org/tools/"),
        ("Termux Wiki", "url:https://wiki.termux.com/"),
    ]),
    ("net", "الشبكات والحماية", "b-cyan", False, [
        ("عرض IP والاتصال", "cmd:ip addr && ping -c 3 1.1.1.1"),
        ("فحص المنافذ المحلية", "cmd:ss -tulnp || netstat -tulnp"),
        ("شرح DNS و1.1.1.1", "url:https://developers.cloudflare.com/1.1.1.1/"),
        ("أساسيات التشفير", "url:https://cryptography.io/"),
        ("فحص روابط وملفات", "url:https://www.virustotal.com/"),
    ]),
    ("apps", "صنع التطبيقات والمنصات", "b-green", False, [
        ("Android Kotlin", "url:https://developer.android.com/kotlin"),
        ("Flutter", "url:https://docs.flutter.dev/"),
        ("React Native", "url:https://reactnative.dev/docs/getting-started"),
        ("PWA Apps", "url:https://web.dev/progressive-web-apps/"),
        ("سيرفر محلي 8080", "cmd:python3 -m http.server 8080"),
        ("فحص حزم Python", "cmd:python3 --version && pip list"),
    ]),
    ("sites", "مواقع سريعة ومراجع البوتات", "b-blue", False, [
        ("GitHub Pages Docs", "url:https://docs.github.com/pages"),
        ("استضافة Render", "url:https://render.com/"),
        ("PHP Official Manual", "url:https://www.php.net/manual/en/"),
        ("Telegram Bot API", "url:https://core.telegram.org/bots/api"),
        ("Manifest JSON", "url:./imports/manifest.json"),
        ("تحديث حزم Termux", "cmd:pkg update -y && pkg upgrade -y"),
    ]),
    ("contact", "حساباتك وتواصلك", "b-red", False, [
        ("نسخ 01037420745", "cmd:01037420745"),
        ("تليجرام @Mido_Boss1", "url:https://t.me/Mido_Boss1"),
        ("قناة التليجرام", "url:https://t.me/midoyoussef11"),
        ("تيك توك", "url:https://www.tiktok.com/@mohamed.youssef0405?_r=1&_t=ZS-9CP52i4G9lx"),
    ]),
]

def render_btn(label, action):
    if action.startswith("url:"):
        href = action[4:]
        target = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
        return f'<a class="mido-btn" href="{href}"{target}>{label}</a>'
    cmd = action[4:]
    return f'<button type="button" class="mido-btn copy-cmd" data-cmd="{cmd}">{label}</button>'

acc_html = []
for sid, title, badge, is_open, actions in sections:
    open_attr = " open" if is_open else ""
    btns = "".join(render_btn(lbl, act) for lbl, act in actions)
    acc_html.append(
        f'<details class="mido-acc"{open_attr}>'
        f'<summary class="mido-sum"><span class="mido-pill {badge}"></span><span>{title}</span></summary>'
        f'<div class="mido-btns">{btns}</div>'
        f'</details>'
    )

idx_path = os.path.join(base, "index.html")
with open(idx_path, "r", encoding="utf-8", errors="ignore") as fh:
    html = fh.read()

html = re.sub(r"<!-- AUTO_IMPORTS_START -->.*?<!-- AUTO_IMPORTS_END -->", "", html, flags=re.S)

style_fix = """<style id="mido-hub-clean-css">
  html,body{max-width:100%!important;overflow-x:hidden!important;min-height:100vh;background:#030407!important}
  body::before{content:"";position:fixed;inset:0;z-index:0;pointer-events:none;
    background:
      repeating-linear-gradient(0deg,rgba(255,255,255,.025) 0 1px,transparent 1px 3px),
      radial-gradient(circle at 50% 8%,rgba(220,38,38,.42),transparent 46%),
      radial-gradient(circle at 85% 90%,rgba(127,29,29,.45),transparent 52%),
      linear-gradient(180deg,#040509 0%,#160409 55%,#030407 100%);
    animation:midoGlitchBg 4s steps(2,end) infinite}
  @keyframes midoGlitchBg{0%{filter:hue-rotate(0deg) contrast(1.08)}50%{filter:hue-rotate(-8deg) contrast(1.2)}100%{filter:hue-rotate(0deg) contrast(1.08)}}
  #mido-splash{position:fixed;inset:0;z-index:9999;display:flex;align-items:center;justify-content:center;padding:16px;
    background:radial-gradient(circle at center,rgba(127,29,29,.65) 0%,#020305 74%);color:#f8fafc;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;transition:opacity .35s ease}
  #mido-splash .box{width:100%;max-width:360px;padding:22px;border:1px solid rgba(239,68,68,.85);border-radius:16px;
    background:rgba(6,8,14,.96);box-shadow:0 0 55px rgba(220,38,38,.55);text-align:right;direction:rtl}
  .mido-skull{font-size:34px;text-align:center;filter:drop-shadow(0 0 12px rgba(239,68,68,.9));animation:midoShake 1.6s infinite}
  @keyframes midoShake{0%,92%,100%{transform:translateX(0)}94%{transform:translateX(-3px)}96%{transform:translateX(3px)}}
  .mido-bar{width:100%;height:10px;border-radius:999px;background:#111827;border:1px solid #450a0a;overflow:hidden;margin:10px 0}
  .mido-bar>i{display:block;height:100%;width:0;background:linear-gradient(90deg,#991b1b,#ef4444,#f87171);transition:width .25s ease}
  .mido-log{font-size:11px;color:#fca5a5;min-height:48px;line-height:1.5;background:#090b12;border:1px solid #271016;border-radius:10px;padding:8px;margin-bottom:10px}
  .mido-code-row{display:grid;grid-template-columns:1fr auto;gap:8px;margin-top:8px}
  .mido-code-in{background:#090b12;border:1px solid #7f1d1d;color:#fecaca;border-radius:10px;padding:9px 10px;font-size:12px}
  #mido-clean-portal{position:relative;z-index:50;width:100%;max-width:980px;margin:14px auto;padding:14px;box-sizing:border-box;
    border-radius:18px;background:rgba(9,12,20,.94);border:1px solid rgba(239,68,68,.45);color:#f8fafc;
    font-family:system-ui,-apple-system,sans-serif;direction:rtl;box-shadow:0 14px 45px rgba(0,0,0,.75)}
  .mido-header{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;margin-bottom:10px}
  .mido-top-actions{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;width:100%}
  .mido-acc{background:rgba(15,20,33,.95);border:1px solid #263248;border-radius:14px;margin-bottom:10px;overflow:hidden}
  .mido-sum{list-style:none;cursor:pointer;padding:13px 14px;font-weight:800;font-size:14px;display:flex;align-items:center;gap:10px;background:#190d16}
  .mido-sum::-webkit-details-marker{display:none}
  .mido-pill{width:10px;height:20px;border-radius:6px;flex:0 0 10px}
  .mido-btns{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;padding:12px}
  @media(min-width:700px){.mido-btns{grid-template-columns:repeat(3,minmax(0,1fr))}}
  .mido-btn{width:100%;box-sizing:border-box;border:1px solid #334155;border-radius:10px;padding:10px 8px;background:#0b101b;color:#f8fafc;
    font-weight:700;font-size:12px;text-decoration:none;display:flex;align-items:center;justify-content:center;text-align:center;min-height:42px;cursor:pointer}
  .mido-btn:active{transform:scale(.98)}
  .b-green{background:#10b981}.b-red{background:#ef4444}.b-blue{background:#2563eb}.b-amber{background:#f59e0b}.b-purple{background:#8b5cf6}.b-cyan{background:#06b6d4}
  .mido-toast{position:sticky;top:8px;z-index:60;background:#450a0a;color:#fecaca;border:1px solid #ef4444;padding:9px 12px;border-radius:10px;font-size:12px;display:none;margin-bottom:10px;text-align:center}
  .mido-files{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px;padding:12px;max-height:320px;overflow:auto}
  .mido-file-card{background:#0b101b;border:1px solid #263248;border-radius:12px;padding:10px;display:flex;flex-direction:column;gap:8px}
  .mido-file-btns{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}
</style>"""

splash = """<div id="mido-splash">
  <div class="box">
    <div class="mido-skull">☠️</div>
    <div style="text-align:center;font-weight:900;font-size:18px;color:#f87171;margin-top:4px">MIDO // DARK CYBER HUB</div>
    <div style="text-align:center;font-size:11px;color:#94a3b8;margin-bottom:8px">LOADING MODULES... <span id="mido-pct">0%</span></div>
    <div class="mido-bar"><i id="mido-bar-fill"></i></div>
    <div id="mido-log" class="mido-log">[BOOT] Initializing dark interface...</div>
    <div id="mido-gate" style="display:none">
      <div style="font-size:11px;color:#cbd5e1">كود وصول شكلي (اختياري - للواجهة فقط):</div>
      <div class="mido-code-row">
        <input id="mido-code-in" class="mido-code-in" type="text" placeholder="اكتب MIDO أو اضغط دخول">
        <button type="button" id="mido-splash-close" class="mido-btn b-red" style="color:#fff;border:0;width:auto;padding:0 14px">دخول</button>
      </div>
      <div style="font-size:10px;color:#64748b;margin-top:6px">ملاحظة: صفحات GitHub Pages عامة ولا توفر حماية تشفير حقيقية.</div>
    </div>
  </div>
</div>"""

portal = (
    "<!-- AUTO_IMPORTS_START -->\n"
    + style_fix
    + "\n"
    + splash
    + f'\n<section id="mido-clean-portal" data-total="{all_count}">\n'
    + '  <div class="mido-header">\n'
    + '    <div><h2 style="margin:0;font-size:18px">☠️ MIDO // DARK CYBER HUB</h2>'
    + f'<div style="font-size:12px;color:#94a3b8">كورسات وأقسام جاهزة • {len(useful)} سكربت مفهرس (بدون .bak)</div></div>\n'
    + '    <div class="mido-top-actions">\n'
    + '      <button type="button" class="mido-btn b-red" style="color:#fff;border:0" id="mido-solo-mode">وضع البوابة فقط</button>\n'
    + '      <button type="button" class="mido-btn b-purple" style="color:#fff;border:0" id="mido-toggle-all">فتح/طي الأقسام</button>\n'
    + '    </div>\n'
    + '  </div>\n'
    + '  <div id="mido-toast" class="mido-toast"></div>\n'
    + f'  {"".join(acc_html)}\n'
    + '  <details class="mido-acc"><summary class="mido-sum"><span class="mido-pill b-amber"></span><span>بحث سريع في السكربتات (اختياري)</span></summary>'
    + '<div style="padding:12px 12px 0"><input id="mido-q" type="search" placeholder="ابحث باسم السكربت..." style="width:100%;box-sizing:border-box;padding:10px 12px;border-radius:10px;border:1px solid #334155;background:#020617;color:#fff"></div>'
    + '<div id="mido-files" class="mido-files"></div></details>\n'
    + f'  <script id="mido-useful-data" type="application/json">{data_json}</script>\n'
    + """  <script>
    (function(){
      const sp = document.getElementById('mido-splash');
      const fill = document.getElementById('mido-bar-fill');
      const pct = document.getElementById('mido-pct');
      const log = document.getElementById('mido-log');
      const gate = document.getElementById('mido-gate');
      const lines = [
        '[OK] Mounting Termux / Kali deck...',
        '[OK] Indexing safe cyber & dev labs...',
        '[WARN] Public Pages gate ready.'
      ];
      let p = 0;
      const timer = setInterval(() => {
        p = Math.min(100, p + 20);
        if (fill) fill.style.width = p + '%';
        if (pct) pct.textContent = p + '%';
        if (log && lines[Math.floor((p-1)/34)]) {
          const line = lines[Math.floor((p-1)/34)];
          if (!log.textContent.includes(line)) log.textContent += '\\n' + line;
        }
        if (p >= 100) {
          clearInterval(timer);
          if (gate) gate.style.display = 'block';
        }
      }, 260);
      const closeSp = () => { if (!sp) return; sp.style.opacity='0'; setTimeout(()=>sp.remove(),320); };
      document.getElementById('mido-splash-close')?.addEventListener('click', closeSp);
      document.getElementById('mido-code-in')?.addEventListener('keydown', e => { if (e.key === 'Enter') closeSp(); });

      const toast = document.getElementById('mido-toast');
      const copy = (t, label) => {
        const done = () => {
          toast.textContent = 'تم نسخ: ' + label;
          toast.style.display = 'block';
          clearTimeout(toast._t);
          toast._t = setTimeout(() => toast.style.display = 'none', 2000);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(done).catch(done);
        else done();
      };
      document.querySelectorAll('.copy-cmd').forEach(b => b.addEventListener('click', () => copy(b.dataset.cmd, b.textContent.trim())));

      const portalEl = document.getElementById('mido-clean-portal');
      let solo = true;
      const applySolo = () => {
        Array.from(document.body.children).forEach(el => {
          if (el !== portalEl && el !== sp && !['SCRIPT','STYLE'].includes(el.tagName)) {
            el.style.display = solo ? 'none' : '';
          }
        });
      };
      applySolo();
      document.getElementById('mido-solo-mode')?.addEventListener('click', () => { solo = !solo; applySolo(); });

      let expanded = false;
      document.getElementById('mido-toggle-all')?.addEventListener('click', () => {
        expanded = !expanded;
        document.querySelectorAll('#mido-clean-portal details.mido-acc').forEach(d => d.open = expanded);
      });

      const items = JSON.parse(document.getElementById('mido-useful-data').textContent || '[]');
      const box = document.getElementById('mido-files');
      const q = document.getElementById('mido-q');
      const draw = () => {
        const k = (q.value || '').trim().toLowerCase();
        const list = k ? items.filter(i => (i.name + i.path).toLowerCase().includes(k)) : items;
        box.innerHTML = list.map(i => {
          const cmd = i.ext === '.py' ? 'python3 ~/mido-hub/' + i.path : 'ls -la ~/mido-hub/' + i.path;
          return '<div class="mido-file-card"><div style="font-weight:700;font-size:12px;word-break:break-all">' + i.name + '</div><div class="mido-file-btns"><a class="mido-btn b-blue" style="color:#fff;border:0" href="./' + i.path + '">فتح</a><button type="button" class="mido-btn b-green" style="color:#052e16;border:0" data-c="' + cmd + '">أمر</button></div></div>';
        }).join('') || '<div style="opacity:.7">لا توجد ملفات مطابقة</div>';
        box.querySelectorAll('button[data-c]').forEach(btn => btn.addEventListener('click', () => copy(btn.dataset.c, 'أمر الملف')));
      };
      q?.addEventListener('input', draw);
      draw();
    })();
  </script>\n"""
    + "</section>\n<!-- AUTO_IMPORTS_END -->"
)

if "</body>" in html:
    html = html.replace("</body>", portal + "\n</body>", 1)
else:
    html += "\n" + portal

with open(idx_path, "w", encoding="utf-8") as fh:
    fh.write(html)

sw_path = os.path.join(base, "sw.js")
if os.path.exists(sw_path):
    with open(sw_path, "r", encoding="utf-8", errors="ignore") as fh:
        sw = fh.read()
    sw = re.sub(r"20261221-\d+", "20261221-10", sw)
    if "20261221-10" not in sw:
        sw += "\n// cache-bust 20261221-10\n"
    with open(sw_path, "w", encoding="utf-8") as fh:
        fh.write(sw)

print("DARK HUB V10 READY:", len(useful), "of", all_count)
