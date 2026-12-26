#!/usr/bin/env python3
# Arabic translation for Apollo Save Tool (GPL-3.0, original by bucanero)
import re, shutil, unicodedata as u
T="""Back=رجوع|Details=تفاصيل|Refresh=تحديث|Select=اختيار|Exit=خروج|Search=بحث|HDD Saves=حفظات الجهاز|USB Saves=حفظات الفلاشة|Trophies=الكؤوس|User Tools=أدوات المستخدم|Online Database=قاعدة الإنترنت|PS1 Virtual Memory Card=ذاكرة PS1|PS2 Virtual Memory Card=ذاكرة PS2|About=حول|Options=خيارات|Saves=الحفظات|Games=الألعاب|Tools=أدوات|Settings=الإعدادات|Cheats=الأكواد|Hex Editor=محرر Hex|No save-games found=لا توجد حفظات|Exit to XMB?=الخروج للقائمة الرئيسية؟|Overwrite?=استبدال؟|OK=موافق|Cancel=إلغاء|Filter=تصفية|Open=فتح|Downloading...=جاري التحميل...|Uploading...=جاري الرفع...|View Save Details=تفاصيل الحفظ|File Backup=نسخ احتياطي|Copy save game to USB=نسخ الحفظ للفلاشة|Copy Save to USB=نسخ للفلاشة|Copy save game to HDD=نسخ الحفظ للجهاز|Delete save game=حذف الحفظ|Delete Save Game=حذف الحفظ|Export Zip to USB=تصدير Zip للفلاشة|Export Zip to HDD=تصدير Zip للجهاز|Change Account ID=تغيير معرف الحساب|Remove Console ID=إزالة معرف الجهاز|Remove copy protection=إزالة حماية النسخ|Apply Changes & Resign=تطبيق التغييرات|Apply Changes=تطبيق|Download to USB=تحميل للفلاشة|Download to HDD=تحميل للجهاز|Export Licenses=تصدير التراخيص|Import Licenses=استيراد التراخيص|Activate PS3 Account=تفعيل حساب PS3|Export Trophies=تصدير الكؤوس|Import Trophies=استيراد الكؤوس|Copy all Saves to USB=نسخ كل الحفظات للفلاشة|Copy all Saves to HDD=نسخ كل الحفظات للجهاز|Bulk Save Management=إدارة كل الحفظات|Memory Card Management=إدارة بطاقة الذاكرة|Start local Web Server=تشغيل خادم الويب|Background Music=موسيقى الخلفية|Menu Animations=حركة القوائم|Sort Saves=ترتيب الحفظات|USB Saves Source=مصدر حفظات الفلاشة|Version Update Check=فحص التحديثات|Update Application Data=تحديث بيانات البرنامج|Clear Local Cache=مسح الملفات المؤقتة|Enable Debug Log=سجل الأخطاء|FTP Server=خادم FTP|Disabled=متوقف|by Name=بالاسم|by Type=بالنوع|by Title ID=بمعرف اللعبة|Saves copied to USB=تم النسخ للفلاشة|Saves copied to HDD=تم النسخ للجهاز|Download error!=فشل التحميل!"""
def forms(c):
    r={}
    for k in ('ISOLATED','FINAL','INITIAL','MEDIAL'):
        try: r[k]=u.lookup(u.name(c)+' '+k+' FORM')
        except KeyError: pass
    return r
def shape(s):
    o=[];i=0;prev=False
    while i<len(s):
        c=s[i]; f=forms(c) if '\u0621'<=c<='\u064a' else {}
        if c=='ل' and i+1<len(s) and s[i+1] in 'اأإآ':
            n={'ا':'','أ':' WITH HAMZA ABOVE','إ':' WITH HAMZA BELOW','آ':' WITH MADDA ABOVE'}[s[i+1]]
            o.append(u.lookup('ARABIC LIGATURE LAM WITH ALEF%s %s FORM'%(n,'FINAL' if prev else 'ISOLATED')));prev=False;i+=2;continue
        if not f: o.append(c);prev=False;i+=1;continue
        nxt=i+1<len(s) and '\u0621'<s[i+1]<='\u064a' and 'FINAL' in forms(s[i+1])
        join=nxt and 'INITIAL' in f
        k=('MEDIAL' if join else 'FINAL') if prev and 'FINAL' in f else ('INITIAL' if join else 'ISOLATED')
        o.append(f.get(k,c));prev=join;i+=1
    return ''.join(o)
def visual(s):
    parts=re.findall(r'[A-Za-z0-9%]+(?:[ .\-][A-Za-z0-9%]+)*|.',shape(s))
    return ''.join(parts[::-1])

def edit(path, old, new):
    s = open(path, encoding='utf-8').read()
    assert old in s, 'not found in %s: %s' % (path, old[:40])
    open(path, 'w', encoding='utf-8').write(s.replace(old, new))

C = 'source/ttf_fonts.c'
s = open(C).read()
if 'face[5]' not in s:
    s = s.replace('static FT_Face face[4];', 'static FT_Face face[5];').replace('f_face[4] = {0, 0, 0, 0};', 'f_face[5] = {0, 0, 0, 0, 0};')
    s, a = re.subn(r'( *)if\(f_face\[3\]\) FT_Set_Pixel_Sizes\(face\[3\], ([^;]*)\);',
        lambda m: m.group(0) + '\n' + m.group(1) + 'if(f_face[4]) FT_Set_Pixel_Sizes(face[4], ' + m.group(2) + ');', s)
    s, b = re.subn(r'else if\(f_face\[3\] && \(index = FT_Get_Char_Index\(face\[3\], (.*?)\)\)!=0\s*&& !FT_Load_Glyph\(face\[3\], index, FT_LOAD_RENDER \)\) slot = face\[3\]->glyph;',
        lambda m: m.group(0) + '\n    else if(f_face[4] && (index = FT_Get_Char_Index(face[4], ' + m.group(1) + '))!=0 && !FT_Load_Glyph(face[4], index, FT_LOAD_RENDER )) slot = face[4]->glyph;', s)
    print('font code edits', a, b)
    assert a and b
    open(C, 'w').write(s)
    line = 'TTFLoadFont(3, "/dev_flash/data/font/SCE-PS3-YG-R-KOR.TTF", NULL, 0);'
    edit('source/main.c', line, line + '\n\tTTFLoadFont(4, APOLLO_DATA_PATH "arabic.ttf", NULL, 0);')

D = 'pkgfiles/USRDIR/DATA/'
shutil.copy('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', D + 'arabic.ttf')
P = D + 'lang_es.po'
t = open(P, encoding='utf-8').read()
have = set(re.findall(r'^msgid "(.*)"$', t, re.M))
new = t.split('\n#:')[0].strip() + '\n\n'
n = 0
for p in T.split('|'):
    a, b = p.split('=', 1)
    if a in have:
        new += 'msgid "%s"\nmsgstr "%s"\n\n' % (a, visual(b))
        n += 1
open(P, 'w', encoding='utf-8').write(new)
print('translated', n)
