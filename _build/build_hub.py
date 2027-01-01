# Course hub. Run: python3 build_hub.py  ->  ../index.html
import os, re
H = os.path.dirname(os.path.abspath(__file__))
n = lambda s: f'<span class="n">{s}</span>'
# the recordings of each meeting: (YouTube id or '' until it is uploaded, label)
REC = {1: [('esIJkot7pak', 'חלק א׳: עד ההפסקה'), ('c-G8rGVlHvk', 'חלק ב׳: אחרי ההפסקה')], 2: [('xTjCtHV8bIE', 'השיעור המלא')], 3: [('YC2izhGAWrY', 'השיעור המלא')], 4: [('FtvLZXZig6k', 'השיעור המלא')], 5: [('UXwhRzXlJwQ', 'השיעור המלא')], 6: [('5RA5rbdL7vo', 'השיעור עד שקף 16. שקפים 17 עד 20 לא נקלטו')], 7: [('l0Vrj_Fqf88', 'השיעור המלא')],
       # one lesson, split in two by a technical fault (Shay, 27.12.2026): both parts must stay, in this order
       8: [('l0tDV0Y-Kok', 'חלק א׳: שקפים 1 עד 3'), ('bE7fAN8D8_g', 'חלק ב׳: שקפים 4 עד 11')],
       9: [('h7ZawseB2JM', 'השיעור המלא')]}


def rec(k, date='5.11.2026'):
    items = ''
    for v, lab in REC.get(k, []):
        inner = (f'<iframe src="https://www.youtube-nocookie.com/embed/{v}" title="הקלטת מפגש {k}, {lab}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>'
                 if v else '<div class="recwait"><span class="play">▶</span><b>הקלטת השיעור</b><span>תעלה כאן בקרוב</span></div>')
        items += f'<div class="recone"><div class="reclab">{lab}</div><div class="recbox">{inner}</div></div>'
    return f'<div class="rec1" id="rec-{k}"><h4>הקלטת המפגש, {n(date)}</h4><div class="recrow">{items}</div></div>'


# Shay, 10.12.2026: the last 10 to 15 minutes of the recording of meeting 6 were lost; slides 15 to 20 carry detailed explanations.
# Checked on the recording 17.12.2026: it stops at 1:22:26 on slide 16 (Scholastic, counter 16 / 62), so slides 17 to 20 are not in it.
APOL6_TOP = ('<section class="apol top"><div class="ic">📢</div><div><h2>מפגש 6: סוף ההקלטה לא נקלט</h2><p>בגלל תקלה טכנית, 10 עד 15 הדקות האחרונות של מפגש 6 '
             'לא נקלטו בהקלטה: היא נעצרת בשקף 16, סקולסטיק. הוספתי למצגת הסברים מפורטים מאוד לשקפים 15 עד 20. <a href="#lesson-6">לפרטים, בכרטיס של מפגש 6</a>.</p></div></section>')


def apol6(a, b):
    return ('<div class="apol"><h4>התנצלות: סוף ההקלטה של מפגש 6 לא נקלט</h4>'
            '<p>בגלל תקלה טכנית, 10 עד 15 הדקות האחרונות של מפגש 6 לא נקלטו בהקלטה. ההקלטה נעצרת בשקף 16, סקולסטיק, ולכן יחס המזומן ושלוש השאלות על הגבייה, שקפים 17 עד 20, אינם בה. אני מתנצל על כך.</p>'
            f'<p>כדי שלא יחסר לכם דבר, הוספתי למצגת הסברים מפורטים מאוד ל<a href="lectures/lecture-6/presentation.html#s-col8">שקפים {n(a)} עד {n(b)}</a>, כולל אלה שלא נקלטו. '
            'בכל אחד מהם יש כפתור ״הסבר נוסף״, ובשאלות ההסבר עובר על כל תשובה. אותם הסברים מופיעים גם בסיכום השיעור.</p>'
            '<p>ואני כאן לכל שאלה, במייל: <a href="mailto:shay.tsaban@gmail.com">shay.tsaban@gmail.com</a>. שוב, מתנצל.</p></div>')


def stop8(a, b, c):
    """Where meeting 8 stopped, checked on the recording 27.12.2026: slide x1r, question 1 solved in numbers."""
    return ('<div class="stop"><span class="st-n">' + str(a) + '</span><div><h4>לאן הגענו במפגש הזה</h4>'
            f'<p>הגענו עד <a href="lectures/lecture-8/presentation.html#x1r"><b>שקף {n(a)}, ״שלושה יחסים: מה שואלים, איך מחשבים, ומה יצא״</b></a>. '
            'פתרנו את החלק המספרי של שאלה 1: טבלת הזהות, דוח רווח והפסד, המאזן ושלושת היחסים.</p>'
            f'<p>עוד לא הגענו לשאלות 2 עד 5, <a href="lectures/lecture-8/presentation.html#p-3">משקף {n(b)} ואילך</a>, ולא ל<a href="lectures/lecture-8/presentation.html#w1">״שאלה 1 במילים״, שקף {n(c)}</a>. כל השקפים נשארו במצגת, עם הפתרונות.</p>'
            '<p class="st-r">ההקלטה נחצתה לשני חלקים בתחילת השיעור בגלל תקלה טכנית. שניהם כאן, לפי הסדר.</p></div></div>')


def at(l, L, i, t='שקף '):
    """A link to one slide of a deck, by its real number."""
    return f'<a href="lectures/lecture-{l}/presentation.html#{i}">{t}{n(sn(L, i))}</a>'


def stop9():
    """Where meeting 9 stopped, checked on the recording 1.1.2027: slide q4, question 4 read and opened. The slides after it moved to meeting 10."""
    a = lambda i, t='שקף ': at(9, SL9, i, t)
    return ('<div class="stop"><span class="st-n">' + str(sn(SL9, 'q4')) + '</span><div><h4>לאן הגענו במפגש הזה</h4>'
            f'<p>הגענו עד <a href="lectures/lecture-9/presentation.html#q4"><b>שקף {n(sn(SL9, "q4"))}, ״שאלה 4: כמה באמת ייגבה״</b></a>. פתרנו בעיפרון את שאלה 2 ואת עיקר שאלה 3: ניתוח אופקי ואנכי, ומה פעולה אחת עושה ליחסים.</p>'
            '<p>את שאלה 4 קראנו ופתחנו, ועוד לא פתרנו. במפגש 10 <a href="#lesson-10">מתחילים אותה מההתחלה</a>, וממשיכים לשאלה 5.</p>'
            f'<p class="st-r">שקפים שדילגנו עליהם נשארו במצגת, לתרגול בבית: {a("x2")} (שאלה 2), ו{a("x3a", "שקפים ")} עד {a("f3", "")} ו{a("x3c", "שקף ")} (שאלה 3).</p></div></div>')


def rec_wait(k, date):
    """A large placeholder until the recording of the meeting is uploaded (Shay, 2026-11-12)."""
    return (f'<div class="rec1" id="rec-{k}"><h4>הקלטת המפגש, {n(date)}</h4><div class="recbig"><div class="rb-in"><span class="rb-play">▶</span>'
            f'<b>הקלטת השיעור</b><span>תועלה כאן אחרי השיעור</span></div></div></div>')


UP = [('11 עד 13', 'יסודות המימון: ריבית וערך הזמן של הכסף, ריבית אפקטיבית וריאלית, החלטות השקעה, לוחות שפיצר, וחזרה לקראת הבחינה')]
D = open(os.path.join(H, '..', 'lectures', 'lecture-1', 'presentation.html'), encoding='utf8').read()
D2 = open(os.path.join(H, '..', 'lectures', 'lecture-2', 'presentation.html'), encoding='utf8').read()
D3 = open(os.path.join(H, '..', 'lectures', 'lecture-3', 'presentation.html'), encoding='utf8').read()
NS3, NX3 = D3.count('<section class="slide'), D3.count('act xlq')
D4 = open(os.path.join(H, '..', 'lectures', 'lecture-4', 'presentation.html'), encoding='utf8').read()
NS4, NX4 = D4.count('<section class="slide'), D4.count('act xlq')
D5 = open(os.path.join(H, '..', 'lectures', 'lecture-5', 'presentation.html'), encoding='utf8').read()
NS5, NX5 = D5.count('<section class="slide'), D5.count('act xlq')
D6 = open(os.path.join(H, '..', 'lectures', 'lecture-6', 'presentation.html'), encoding='utf8').read()
NS6, NX6 = D6.count('<section class="slide'), D6.count('act xlq')
D7 = open(os.path.join(H, '..', 'lectures', 'lecture-7', 'presentation.html'), encoding='utf8').read()
NS7, NX7 = D7.count('<section class="slide'), D7.count('act xlq')
D8 = open(os.path.join(H, '..', 'lectures', 'lecture-8', 'presentation.html'), encoding='utf8').read()
NS8, NX8 = D8.count('<section class="slide'), D8.count('act xlq')
D9 = open(os.path.join(H, '..', 'lectures', 'lecture-9', 'presentation.html'), encoding='utf8').read()
NS9, NX9 = D9.count('<section class="slide'), D9.count('act xlq')
D10 = open(os.path.join(H, '..', 'lectures', 'lecture-10', 'presentation.html'), encoding='utf8').read()
NS10, NX10 = D10.count('<section class="slide'), D10.count('act xlq')
_ids = lambda D: re.findall(r'<section class="slide[^"]*"(?: data-bk="[^"]*")? id="([^"]+)"', D)
SL3, SL4, SL5, SL6, SL7, SL8, SL9, SL10 = _ids(D3), _ids(D4), _ids(D5), _ids(D6), _ids(D7), _ids(D8), _ids(D9), _ids(D10)
sn = lambda L, i: L.index(i) + 1          # the slide number of a slide id, as the deck shows it
NS2, NX2 = D2.count('<section class="slide'), D2.count('act xlq')
NS, NX, NM = D.count('<section class="slide'), D.count('act xlq'), D.count('class="mc"')
NB = len(re.findall(r"^E\('", open(os.path.join(H, 'booklet.py'), encoding='utf8').read(), re.M))
_ns = {}
exec(open(os.path.join(H, 'booklet.py'), encoding='utf8').read(), _ns)
MEET, MEET_T = _ns['MEET'], _ns['MEET_T']

MAPNOTE = ' · '.join(f'אחרי מפגש {n(m)}: ' + ', '.join(n(i) for i in ids) for m, ids in MEET.items())


# what to solve after meeting 2, in order (Shay, 2026-11-12: a compact table under the meeting that says exactly what and why)
_S2 = [('1', 'גלידריית תמר: 13 עסקאות בטבלת הזהות', 'מצגת מפגש 2, חלק 4 (שקפים 35 עד 42), או קובץ התרגול של מפגש 2, הגיליונות ״שלב 1״ עד ״שלב 3״', 'שנה שלמה של עסק, לבד: מאזן בלבד, הכנסות והוצאות, ואז גבייה, קרן וריבית ומס', '״הצעד הבא״ בשקף, או קובץ הפתרונות של מפגש 2'),
       ('2', 'קפה נועה: עסקאות 1 עד 14 שפתרנו בכיתה', 'קובץ התרגול של מפגש 2, הגיליונות ״עסקה 1״ עד ״עסקה 14״', 'חזרה: לפתור שוב בלי להסתכל, עד שהבקרה 0 בכל שורה', 'קובץ הפתרונות של מפגש 2'),
       ('3', 'חוברת: תרגיל 1-2', 'קובץ התרגילים של מפגש 2 (למטה בכרטיס)', 'משוואת המאזן לאורך שנה: הרווח נצבר בהון העצמי', 'הפתרונות של מפגש 2 בחוברת')]
SOLVE2 = ('<div class="todo solve"><h4>📝 מה לפתור אחרי מפגש 2, ובאיזה סדר</h4><table class="slv"><tr><th></th><th>מה</th><th>איפה</th><th>על מה זה מתרגל</th><th>בודקים ב</th></tr>'
          + ''.join(f'<tr><td class="k">{n(k)}</td><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for k, a, b, c, d in _S2)
          + '</table><p class="slvn"><b>עוד לא:</b> סיכום העמודות, דוח רווח והפסד ומאזן מתוך הטבלה, ותרגיל עומר. נלמד אותם בתחילת מפגש 3, ואז נפתח גם את התרגול שלהם.</p></div>')


# what to solve after meetings 3 and 4, in order: the same compact table as meeting 2
def solve(m, rows, later):
    return (f'<div class="todo solve"><h4>📝 מה לפתור אחרי מפגש {m}, ובאיזה סדר</h4><table class="slv"><tr><th></th><th>מה</th><th>איפה</th><th>על מה זה מתרגל</th><th>בודקים ב</th></tr>'
            + ''.join(f'<tr><td class="k">{n(k)}</td><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for k, (a, b, c, d) in enumerate(rows, 1))
            + f'</table><p class="slvn">{later}</p></div>')


SOLVE3 = solve(3, [
    ('שמונת תרגולי העצמי', f'מצגת מפגש 3, חלק 5 (שקפים {sn(SL3, "t-1")} עד {sn(SL3, "t-8")}), או קובץ התרגול של מפגש 3', 'שני מיונים, מספרת ליאת מהטבלה ועד המאזן, פרמיה, חילוץ רווח ומציאת טעות', '״הצעד הבא״ בשקף, או קובץ הפתרונות של מפגש 3'),
    ('מעבדת התיקונים של עומר, שוב, בלי להסתכל', f'מצגת מפגש 3, חלק 4 (שקפים {sn(SL3, "s-omer")} עד {sn(SL3, "x-o6")})', 'כל הדרך: 12 עסקאות, סיכום העמודות, דוח רווח והפסד ומאזן', '״הצעד הבא״ בשקף, או קובץ הפתרונות של מפגש 3'),
    ('חוברת: תרגיל 2-6', 'קובץ התרגילים של מפגש 3 (למטה בכרטיס)', 'משורת הסיכום של טבלת הזהות לשני הדוחות, והעודפים בסוף השנה', 'הפתרונות של מפגש 3 בחוברת')],
    '<b>עוד לא:</b> ניתוח הדוחות, אופקי, אנכי ויחסים. נלמד אותו במפגש 4, ואז נפתח גם את התרגול שלו.')
SOLVE4 = solve(4, [
    ('עשרת תרגולי העצמי, לפי הסדר', f'מצגת מפגש 4, חלק 6 (שקפים {sn(SL4, "t-11")} עד {sn(SL4, "t-19")}), ואת הגיליונות גם בקובץ התרגול של מפגש 4', 'שלושה גיליונות, מיון של שאלות לכלים, תרגיל מסכם של גלידריית תמר, שתי טעויות לחפש ושאלת שיפוט', '״הצעד הבא״ בשקף, או קובץ הפתרונות של מפגש 4'),
    ('שני הגיליונות של השיעור, שוב', f'מצגת מפגש 4 (שקפים {sn(SL4, "x-an-hor")} ו-{sn(SL4, "x-an-ver")})', 'ניתוח אופקי וניתוח אנכי על קפה נועה', 'קובץ הפתרונות של מפגש 4'),
    ('חוברת: תרגילים 3-6 ו-3-8', 'קובץ התרגילים של מפגש 4 (למטה בכרטיס)', 'ניתוח אופקי ואנכי ושיעורי רווח, ומבנה המאזן של קונדיטוריית הדס', 'הפתרונות של מפגש 4 בחוברת')],
    '<b>עוד לא:</b> היחסים הפיננסיים. נזילות במפגשים 5 עד 7, ימים ומחזור המזומנים במפגש 7.')
SOLVE5 = solve(5, [
    ('ששת תרגולי העצמי, לפי הסדר', f'מצגת מפגש 5, חלק 4 (שקפים {sn(SL5, "t-1")} עד {sn(SL5, "t-6")}), ואת הגיליונות גם בקובץ התרגול של מפגש 5', 'מיון, חנות הצילום של גיל, מגזין העיר, למה היחס המהיר נמוך כל כך, על איזה יחס יסתכל הספק, ומאיה מול הנחה', '״הצעד הבא״ בשקף, או קובץ הפתרונות של מפגש 5'),
    ('הגיליונות של השיעור, שוב', f'מצגת מפגש 5 (שקפים {sn(SL5, "x-cr")}, {sn(SL5, "x-dress")} ו-{sn(SL5, "x-q3")})', 'גל הפקות ושלושת העסקים', 'קובץ הפתרונות של מפגש 5'),
    ('חוברת: תרגיל 3-1', 'קובץ התרגילים של מפגש 5 (למטה בכרטיס)', 'אופק אלקטרוניקה: שלושת יחסי הנזילות לשתי שנים', 'הפתרונות של מפגש 5 בחוברת')],
    '<b>עוד לא:</b> כמה באמת ייגבה, ומתי הכסף חוזר: גבייה דיפרנציאלית, ימי לקוחות ומחזור המזומנים. נלמד אותם במפגשים 6 ו-7, ואז נפתח גם את התרגול שלהם.')
SOLVE6 = solve(6, [
    ('ששת תרגולי העצמי, לפי הסדר', f'מצגת מפגש 6, חלק 3 (שקפים {sn(SL6, "t-1")} עד {sn(SL6, "t-6")}), ואת הגיליונות גם בקובץ התרגול של מפגש 6', 'מיון לסטים של אחוזים, גיול של תחנת רדיו, הוצאת קטנטנים, אולפני תדר לפי גיל החוב, מאפייה מול חנות גאדג׳טים, וגל מול הבנק', '״הצעד הבא״ בשקף, או קובץ הפתרונות של מפגש 6'),
    ('שקפים 15 עד 20, עם ההסבר המפורט', f'מצגת מפגש 6 (שקפים {sn(SL6, "s-col8")} עד {sn(SL6, "m-r3")}), הכפתור ״הסבר נוסף״ בכל שקף', 'מאיפה באים האחוזים, סקולסטיק, יחס מזומן, ושלוש השאלות על גבייה', 'ההסבר נמצא בשקף עצמו, וגם בסיכום השיעור'),
    ('הגיליון של השיעור, שוב', f'מצגת מפגש 6 (שקף {sn(SL6, "x-adj")})', 'שלושת העסקים: כמה יגיע באמת לקופה, ומה קורה כשהאחוזים משתנים', 'קובץ הפתרונות של מפגש 6'),
    ('חוברת: תרגיל 3-9', 'קובץ התרגילים של מפגש 6 (למטה בכרטיס)', 'אופק אלקטרוניקה: יחס שוטף מציאותי לשתי שנים', 'הפתרונות של מפגש 6 בחוברת')],
    '<b>עוד לא:</b> מתי הכסף חוזר: ימי לקוחות, ימי ספקים ומחזור המזומנים. נלמד אותם במפגש 7, ואז נפתח גם את התרגול שלהם.')
SOLVE7 = solve(7, [
    ('חמשת תרגולי העצמי, לפי הסדר', f'מצגת מפגש 7, חלק 5 (שקפים {sn(SL7, "t-1")} עד {sn(SL7, "t-5")}), ואת הגיליונות גם בקובץ התרגול של מפגש 7', 'סולם של חמש מדרגות, מהקל אל הקשה: מיון לכלים, טעות לחפש, משרד פרסום, חנות ספרים, ושאלת שיפוט על אותו יחס שוטף', '״הצעד הבא״ בשקף, או קובץ הפתרונות של מפגש 7'),
    ('הגיליונות של השיעור, שוב', f'מצגת מפגש 7 (שקפים {sn(SL7, "x-days")}, {sn(SL7, "x-ccc")} ו-{sn(SL7, "x-g7")})', 'גל הפקות והוצאת דפים', 'קובץ הפתרונות של מפגש 7'),
    ('חוברת: תרגיל 3-2', 'קובץ התרגילים של מפגש 7 (למטה בכרטיס)', 'אופק אלקטרוניקה: ימי לקוחות, מלאי וספקים, ומחזור המזומנים', 'הפתרונות של מפגש 7 בחוברת')],
    'במפגש 8: חזרה על כל החומר, בשאלות פתוחות.')
SOLVE8 = solve(8, [
    ('חמש השאלות הגדולות', 'מצגת מפגש 8. את כל 17 הגיליונות אפשר לפתור גם בקובץ התרגול של מפגש 8', 'כל החומר של מפגשים 1 עד 7, בשאלות פתוחות', 'התשובות בשקף, או קובץ הפתרונות של מפגש 8'),
    ('מה שנתקעתם בו', 'התרגול העצמי והחוברת של אותו מפגש, בכרטיס שלו למעלה', 'השלמה לפי הנושא', 'קובצי הפתרונות של אותו מפגש')],
    'ממפגש 9 עוברים ליסודות המימון.')
SOLVE9 = solve(9, [
    ('שאלה 2: הגיליון', f'{at(9, SL9, "q2", "השאלה בשקף ")}, {at(9, SL9, "x2", "הגיליון בשקף ")}. או בקובץ התרגול של מפגש 9', 'אחוזים מהמכירות ומהנכסים, העודפים ושלושת היחסים', 'הפתרון שבאותו שקף, או קובץ הפתרונות של מפגש 9'),
    ('שאלה 3, סעיפים א עד ג: ארבעה גיליונות', f'{at(9, SL9, "q3", "השאלה בשקף ")}, {at(9, SL9, "x3a", "הגיליונות בשקפים ")} עד {at(9, SL9, "f3", "")}. או בקובץ התרגול', 'ניתוח אופקי ואנכי, מבנה המאזן ושלושת היחסים, לשתי שנים', 'הפתרון שבאותו שקף, או קובץ הפתרונות'),
    ('שאלה 3, סעיף ד: שלוש פעולות', f'{at(9, SL9, "p3c", "הדוגמה בעיפרון בשקף ")}, {at(9, SL9, "x3c", "הגיליון בשקף ")}. או בקובץ התרגול', 'מה כל פעולה עושה ליחסים, ומה היא עושה לקופה', 'הפתרון שבאותו שקף, או קובץ הפתרונות')],
    '<b>עוד לא:</b> שאלות 4 ו-5. נפתור אותן במפגש 10, והתרגול שלהן נמצא בקובץ של מפגש 10.')
SOLVE10 = solve(10, [
    ('הגיליונות של שאלה 4', f'{at(10, SL10, "q4", "השאלה בשקף ")}, {at(10, SL10, "f4", "הגיליונות בשקפים ")} ו-{at(10, SL10, "x4", "")}. או בקובץ התרגול של מפגש 10', 'גיל החוב, גבייה צפויה, יחס שוטף מציאותי, והמועד שבחוק', 'הפתרון שבאותו שקף, או קובץ הפתרונות של מפגש 10'),
    ('הגיליונות של שאלה 5', f'{at(10, SL10, "q5", "השאלה בשקף ")}, הגיליונות בשקפים {at(10, SL10, "f5", "")}, {at(10, SL10, "x5a", "")}, {at(10, SL10, "f5b", "")} ו-{at(10, SL10, "x5c", "")}. או בקובץ התרגול', 'חילוץ יתרות, מחזור המזומנים, מקורות ושימושים, והחלטה', 'הפתרון שבאותו שקף, או קובץ הפתרונות'),
    ('ארבע התשובות במילים', f'{at(10, SL10, "w2", "שקפים ")} עד {at(10, SL10, "w5", "")}', 'משפט תשובה, מספר שתומך בו, ומה הוא אומר', 'המחוון שליד כל תשובה')],
    'ליסודות המימון עוברים אחרי שמסיימים את שאלות 4 ו-5.')
def bk(m):
    """The part of the exercise booklet that belongs to meeting m: only exercises on what that meeting taught."""
    ids = MEET[m]
    lst = ', '.join(n(i) for i in ids)
    return (f'<div class="grp bkm"><h5>4. חוברת התרגילים: רק מה שנלמד במפגש {m}</h5><p class="bkl">תרגילים {lst} מהחוברת. אלה כל התרגילים שאפשר לפתור עכשיו; כל השאר מחכים למפגשים הבאים.</p><div class="links">'
            f'<a class="lk s" href="materials/booklet-m{m}.pdf" target="_blank" rel="noopener"><span class="e">📘</span><span><b>התרגילים של מפגש {m} (PDF)</b><span class="d">{n(len(ids))} תרגילים, השאלה המלאה של כל אחד.</span></span></a>'
            f'<a class="lk x" href="materials/booklet-m{m}-practice.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול שלהם (Excel)</b><span class="d">גיליון לכל תרגיל, תאים צהובים ריקים לנוסחאות.</span></span></a>'
            f'<a class="lk r" href="materials/booklet-m{m}-solutions.pdf" target="_blank" rel="noopener"><span class="e">✅</span><span><b>הפתרונות שלהם (PDF)</b><span class="d">הנוסחה בכל תא, התוצאה והמסקנה.</span></span></a>'
            f'<a class="lk r" href="materials/booklet-m{m}-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות שלהם (Excel)</b><span class="d">אותם גיליונות, עם נוסחאות חיות.</span></span></a>'
            '</div></div>')
ups = ''.join(f'<li><span class="un" style="display:block;width:auto;height:auto;padding:5px 12px;white-space:nowrap;flex:none">{" עד ".join(n(x) for x in i.split(" עד "))}</span><span>{t}</span><em>בקרוב</em></li>' for i, t in UP)
src = open(os.path.join(H, '..', '..', 'finance-for-managers', 'index.html'), encoding='utf8').read()
css = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
css += '''
.cgrid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}
.cnote{font-size:15px;color:var(--mut);margin-top:8px}
.bkm .bkl{font-size:15.5px;color:var(--ink2);margin:-2px 0 8px}
.apol{background:#fff4e5;border:2px solid #f0a33a;border-radius:14px;padding:14px 18px;margin:12px 0 4px;line-height:1.55}
.apol h4{margin:0 0 6px;color:#9a4f00;font-size:17px}.apol p{margin:4px 0;font-size:15.5px}
.stop{display:flex;gap:14px;align-items:flex-start;background:#e9f7f3;border:2px solid #0f7f6b;border-radius:14px;padding:14px 18px;margin:16px 0 4px;line-height:1.55}
.stop h4{margin:0 0 4px;color:#0b5f50;font-size:17px}.stop p{margin:4px 0;font-size:15.5px}.stop a{color:#0b5f50;text-decoration:underline;text-underline-offset:3px}.stop .st-r{color:#4a5568}.st-n{flex:none;display:grid;place-items:center;width:50px;height:50px;border-radius:50%;background:#0f7f6b;color:#fff;font-weight:800;font-size:23px}
.apol.top{display:flex;gap:14px;align-items:flex-start;margin:16px 0 0}.apol.top .ic{font-size:28px}.apol.top h2{margin:0 0 4px;font-size:19px;color:#9a4f00}
.slv{width:100%;border-collapse:collapse;font-size:15.5px;line-height:1.4;background:#fff;border-radius:10px;overflow:hidden}
.slv th{background:#1b2d55;color:#fff;text-align:right;padding:6px 10px;font-weight:700}
.slv td{border-bottom:1px solid #f0e2b4;padding:7px 10px;vertical-align:top}
.slv td.k{font-weight:800;color:#c4421f;font-size:18px;text-align:center;width:28px}
.slvn{font-size:15.5px;margin-top:10px;color:#4a4130}
@media (max-width:760px){.slv,.slv tbody,.slv tr,.slv td{display:block;width:100%}.slv tr:first-child{display:none}.slv tr{border-bottom:2px solid #f0b429;padding:6px 0}.slv td{border:0;padding:2px 8px}.slv td.k{text-align:right}}
.grp{margin-bottom:14px}.grp h5{font-size:15.5px;font-weight:800;color:var(--navy2);margin:0 0 8px}
@media (max-width:760px){.cgrid{grid-template-columns:1fr}}
.contact{margin-top:14px;background:#fff7e0;border:2px solid #f0b429;border-radius:18px;padding:16px 24px;display:flex;gap:16px;align-items:center}
.contact .ic{font-size:34px;flex:none}
.contact h2{font-size:20px;font-weight:800;line-height:1.3;color:var(--navy2)}
.contact h2 a{direction:ltr;unicode-bidi:isolate;display:inline-block;text-decoration:underline;overflow-wrap:anywhere}
.contact p{font-size:16.5px;line-height:1.45;margin-top:3px;color:#4a4130}
@media (max-width:760px){.contact{padding:14px 16px}.contact .ic{display:none}.contact h2{font-size:18px}}
.live{margin-top:-26px;position:relative;z-index:2;background:linear-gradient(120deg,#ff6a4d,#ff8f5a);color:#fff;border-radius:20px;padding:22px 28px;display:flex;gap:20px;align-items:center;box-shadow:0 14px 34px rgba(255,106,77,.35)}
.live .ic{font-size:44px;flex:none}
.live h2{font-size:26px;font-weight:800;line-height:1.2}
.live p{font-size:16.5px;margin-top:4px;line-height:1.4}
.live p a{text-decoration:underline;font-weight:700}
.live .go{flex:none;margin-right:auto;background:#fff;color:#c4421f;font-weight:800;font-size:19px;padding:14px 26px;border-radius:14px;text-align:center;transition:transform .15s}
.live .go:hover{transform:translateY(-2px)}
.live .go small{display:block;font-weight:600;font-size:13px;color:#5d6a86}
@media (max-width:760px){.live{flex-direction:column;align-items:stretch;padding:20px 18px;margin-top:-18px}.live .ic{display:none}.live .go{margin-right:0}}
.solutions{margin-top:18px;background:#fff;border-radius:20px;padding:24px 28px;display:flex;gap:22px;align-items:flex-start;box-shadow:0 2px 0 var(--line),0 10px 30px rgba(22,33,58,.07);border-right:8px solid #6d4df2}
.solutions .ic{font-size:44px;flex:none}
.solutions h3{font-size:22px;font-weight:800;line-height:1.25}
.solutions .tag{display:inline-block;background:#ece8ff;color:#4f33c9;border-radius:99px;padding:2px 14px;font-weight:700;font-size:14px;margin-bottom:6px}
.solutions p{font-size:16px;color:var(--ink2);margin-top:6px}
.solutions .warn{margin-top:12px;background:#fff7e0;border-right:5px solid #f0b429;border-radius:10px;padding:10px 14px;font-size:15px;color:#4a4130}
.solutions .btn2{flex:none;margin-right:auto;align-self:center;background:#6d4df2;color:#fff;font-weight:800;font-size:17px;padding:12px 22px;border-radius:14px;text-align:center;transition:transform .15s}
.solutions .btn2:hover{transform:translateY(-2px)}
.solutions .btn2 small{display:block;font-weight:500;font-size:13px;opacity:.9}
.lk.x .e{background:#e3f6ea}.lk.r .e{background:#fff0d2}
.draft{display:inline-block;background:#fff0d2;border:1.5px dashed #a86703;color:#7a4a00;border-radius:8px;padding:0 8px;font-size:15px;vertical-align:middle;margin-right:6px}.rec1{margin-top:18px}.recbig{position:relative;aspect-ratio:16/9;width:100%;border-radius:18px;overflow:hidden;background:radial-gradient(circle at 30% 20%,#3b5fa8,#16213a 70%);box-shadow:0 10px 26px rgba(15,27,51,.22);display:grid;place-items:center}.rb-in{display:flex;flex-direction:column;align-items:center;gap:8px;color:#d6e0f7;text-align:center}.rb-play{width:86px;height:86px;border-radius:50%;background:rgba(255,255,255,.16);border:2px solid rgba(255,255,255,.4);display:grid;place-items:center;font-size:34px;color:#fff;direction:ltr}.rb-in b{color:#fff;font-size:24px}.rb-in span:last-child{font-size:18px;color:#ffd37a;font-weight:700}.rec1 h4{margin-bottom:8px}.recrow{display:flex;gap:12px;flex-wrap:wrap}.recone{flex:1 1 220px;min-width:0;margin-bottom:12px}.reclab{font-size:15px;font-weight:700;color:var(--navy2);margin-bottom:5px}
.recbox{position:relative;aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:linear-gradient(150deg,#0f1b33,#27447f);box-shadow:0 6px 18px rgba(15,27,51,.18)}
.recbox iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.recwait{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;color:#d6e0f7;text-align:center;font-size:15px}
.recwait .play{width:54px;height:54px;border-radius:50%;background:rgba(255,255,255,.14);display:grid;place-items:center;font-size:22px;color:#fff;margin-bottom:6px;direction:ltr}
.recwait b{color:#fff;font-size:17px}
.todo{margin:0 30px 26px;background:#fff7e0;border:2px solid #f0b429;border-radius:18px;padding:18px 22px}
.todo h4{font-size:18px;color:var(--navy2);margin-bottom:8px}
.todo ol{padding-inline-start:22px;font-size:16px;line-height:1.6}
.ups{list-style:none;margin-top:18px;background:var(--card);border-radius:18px;box-shadow:0 2px 0 var(--line);overflow:hidden}
.ups li{display:flex;gap:14px;align-items:center;padding:11px 22px;border-bottom:1px solid var(--line);font-size:16.5px;font-weight:600}
.ups li:last-child{border:0}
.ups .un{flex:none;min-width:34px;padding:0 6px;white-space:nowrap;height:34px;border-radius:10px;background:#eef0f6;color:var(--navy2);display:grid;place-items:center;font-weight:800}
.ups em{margin-right:auto;font-style:normal;color:var(--mut);font-size:14px;font-weight:500}
@media (max-width:760px){.solutions{flex-direction:column;padding:20px 18px}.solutions .btn2{margin-right:0;width:100%}.todo{margin:0 18px 22px;padding:14px 16px}.ups li{padding:10px 14px}}
'''
page = f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>מימון וניתוח פיננסי למנהלים | אתר הקורס</title>
<meta name="description" content="אתר הקורס מימון וניתוח פיננסי למנהלים, המסלול האקדמי של המכללה למנהל: מצגות אינטראקטיביות עם גיליונות Excel חיים, סיכומים, חוברת תרגילים וקובצי תרגול.">
<link rel="stylesheet" href="assets/fonts.css">
<style>{css}</style>
</head>
<body>
<header class="hero"><div class="wrap">
<div class="kick"><span>המסלול האקדמי של המכללה למנהל · בית הספר לתקשורת וניהול · סמסטר א׳ תשפ״ז</span></div>
<h1>מימון וניתוח פיננסי למנהלים</h1>
<p class="lead">הקורס עוסק בקריאה ובניתוח של דוחות כספיים, וביסודות המימון: ריבית, ערך הזמן של הכסף, הלוואות והחלטות השקעה. לכל מפגש באתר: מצגת אינטראקטיבית עם גיליונות Excel חיים שבודקים את הנוסחה שלכם, סיכום כתוב וקובץ תרגול. חוברת תרגילים עם פתרונות, נמצאת בקובצי הקורס.</p>
<p class="meta">ד״ר שי צבאן · קוד הקורס {n('432348')}</p>
</div></header>
<main class="wrap">
<section class="contact" id="contact" style="margin-top:-26px;position:relative;z-index:2">
<div class="ic">✉️</div>
<div><h2>פניות לד״ר שי צבאן במייל: <a href="mailto:shay.tsaban@gmail.com">shay.tsaban@gmail.com</a></h2>
<p><b>חובה לרשום בכל פנייה את שם המוסד ואת שם הקורס.</b></p></div>
</section>
{APOL6_TOP}
<section class="block" id="course-files">
<h2 class="sec">קובצי הקורס</h2>
<div class="cgrid">
<a class="lk s" href="materials/syllabus.pdf" target="_blank" rel="noopener"><span class="e">📋</span><span><b>סילבוס הקורס (PDF)</b><span class="d">ההספק בפועל ותוכנית 13 המפגשים, קריאה, מדיניות הקורס, והציון: מבחן מסכם, {n('100%')}.</span></span></a>
<a class="lk s" href="materials/booklet.pdf" target="_blank" rel="noopener"><span class="e">📘</span><span><b>חוברת תרגילים (PDF)</b><span class="d">{n(NB)} תרגילים, מסודרים לפי נושאים. ליד כל מפגש למטה: רק התרגילים שלו, בקובץ נפרד.</span></span></a>
<a class="lk x" href="materials/booklet-practice.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול של החוברת (Excel)</b><span class="d">גיליון לכל תרגיל: הנתונים בתאים כחולים, ותאים צהובים ריקים לנוסחאות שלכם.</span></span></a>
<a class="lk r" href="materials/booklet-solutions.pdf" target="_blank" rel="noopener"><span class="e">✅</span><span><b>פתרונות החוברת (PDF)</b><span class="d">לכל תרגיל: הנוסחה בכל תא, התוצאה והמסקנה. פותחים רק אחרי שפותרים.</span></span></a>
<a class="lk r" href="materials/booklet-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות של החוברת (Excel)</b><span class="d">אותם גיליונות, עם נוסחאות חיות.</span></span></a>
</div>
<p class="cnote">מדיניות בינה מלאכותית: היתר מלא. חובה לבדוק את אמינות התוצרים, לציין את השימוש, ולמלא טופס הצהרה באתר הקורס. פתרונות החוברת מתפרסמים לצד התרגילים. כדאי לפתור קודם לבד.</p>
<p class="cnote"><b>מה מתרגלים אחרי כל מפגש?</b> {MAPNOTE}. התרגילים האחרים בחוברת מחכים למפגשים הבאים.</p>
</section>
<section class="block">
<h2 class="sec">המפגשים</h2>
<article class="lec" id="lesson-1">
<div class="lec-head"><div class="lec-n">1</div><div><h3>מבוא: חשבונאות פיננסית ומידע לקבלת החלטות</h3><div class="sub">מפגש {n(1)} · {n("5.11.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>מה צריך לדעת על חברה: הכנסות, הוצאות ורווח</li>
<li>דוח רווח והפסד, שורה אחר שורה, וסיווג הוצאות לקטגוריות</li>
<li>בסיס מצטבר: מתי נרשמת הכנסה</li>
<li>הדוח על המצב הכספי: נכסים והתחייבויות שוטפים ולא שוטפים, והון עצמי כמקור מימון</li>
<li>תרגול עצמי: עשרה תרגולים, כל אחד עם גיליון, רמזים, פתרון צעד אחר צעד וכפתור ״הסבר נוסף״</li>
</ul>{rec(1)}</div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-1/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS)} שקפים, וגיליון Excel חי ליד כל שאלה ({n(NX)} גיליונות), עם בדיקה, רמזים ופתרון צעד אחר צעד.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-1/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, השאלות והפתרון שלהן בגיליון, ומילון מושגים.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-1.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול של מפגש 1 (Excel)</b><span class="d">כל {n(NX)} השאלות של המצגת, באותן כתובות תאים. התאים הצהובים ריקים: כותבים בהם את הנוסחאות.</span></span></a>
<a class="lk r" href="materials/practice-1-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות של מפגש 1 (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
{bk(1)}
</div>
</div>
<div class="todo"><h4>📝 מה עושים בשיעור {n(1)}</h4><ol>
<li><b>בשיעור:</b> עובדים במצגת, בגיליונות שבתוך השקפים.</li>
<li><b>אחרי השיעור:</b> קוראים את הסיכום, ופותרים בקובץ התרגול את כל השאלות של המצגת. אחר כך בודקים בקובץ הפתרונות.</li>
<li><b>מהחוברת:</b> התרגילים של מפגש 1 ({', '.join(n(i) for i in MEET[1])}), בקובץ הנפרד שלמעלה, ובדיקה מול הפתרונות שלהם.</li>
</ol></div>
</article>
<article class="lec" id="lesson-2">
<div class="lec-head"><div class="lec-n">2</div><div><h3>הזהות החשבונאית: כל עסקה בטבלה אחת</h3><div class="sub">מפגש {n(2)} · {n("12.11.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>רענון של מפגש 1: פעילות, רווח והפסד, ומאזן</li>
<li>לכל נכס יש מקור מימון: הזהות החשבונאית</li>
<li>טבלת הזהות: עמודה לכל חשבון, והכנסות והוצאות בתוך ההון העצמי</li>
<li>עסקאות שנוגעות רק במאזן, ועסקאות של הכנסות והוצאות</li>
<li>תרגול עצמי: גלידריית תמר, שנה שלמה בטבלת הזהות, בשלושה שלבים עם פתרון מלא</li>
</ul>{rec(2, "12.11.2026")}</div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-2/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS2)} שקפים, וגיליון Excel חי ליד כל שאלה ({n(NX2)} גיליונות), עם בדיקה, רמזים ופתרון צעד אחר צעד.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-2/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, טבלאות הזהות והפתרון שלהן בגיליון, ומילון מושגים.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-2.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול של מפגש 2 (Excel)</b><span class="d">כל {n(NX2)} השאלות של המצגת, באותן כתובות תאים. התאים הצהובים ריקים.</span></span></a>
<a class="lk r" href="materials/practice-2-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות של מפגש 2 (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
{bk(2)}
</div>
</div>
{SOLVE2}
</article>
<article class="lec" id="lesson-3">
<div class="lec-head"><div class="lec-n">3</div><div><h3>מהזהות לדוחות: שנה שלמה, מהטבלה ועד המאזן</h3><div class="sub">מפגש {n(3)} · {n("19.11.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>רענון של מפגש 2: מקור מימון, טבלת הזהות, והרווח בתוך ההון</li>
<li>קפה נועה, 2027: שנה שלמה מיתרות הפתיחה ועד המאזן, עסקה בכל שקף</li>
<li>מהטבלה לדוחות: מה הולך לאן, ופירוט של כל שורה בדוח</li>
<li>תרגיל מלא עם פתרון מלא: מעבדת התיקונים של עומר</li>
<li>תרגול עצמי: שמונה תרגולים עם פתרון מלא</li>
</ul>{rec(3, "19.11.2026")}</div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-3/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS3)} שקפים, וגיליון Excel חי ליד כל שאלה ({n(NX3)} גיליונות), עם בדיקה, רמזים ופתרון צעד אחר צעד.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-3/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הטבלאות, הדוחות והפתרון שלהם בגיליון, ומילון מושגים.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-3.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול של מפגש 3 (Excel)</b><span class="d">כל {n(NX3)} השאלות של המצגת, באותן כתובות תאים. התאים הצהובים ריקים.</span></span></a>
<a class="lk r" href="materials/practice-3-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות של מפגש 3 (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
{bk(3)}
</div>
</div>
{SOLVE3}
</article>
<article class="lec" id="lesson-4">
<div class="lec-head"><div class="lec-n">4</div><div><h3>ניתוח בסיסי של דוחות כספיים</h3><div class="sub">מפגש {n(4)} · {n("26.11.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>רענון בתרשים: הדרך מעסקה לדוחות, בשש תחנות</li>
<li>סיפור מקרה: נועה בבנק, ולמה מספר אחד לבד לא מספיק</li>
<li>ניתוח אופקי: רכיב אחר רכיב, ואז הכול יחד</li>
<li>ניתוח אנכי ושיעורי רווח: כמה נשאר מכל שקל של מכירות</li>
<li>מבנה המאזן: מה יש לחברה, ומי מימן</li>
<li>כרטיס כלי אחרי כל כלי, מה למדנו, וכרטיס כיס עם ארבע הנוסחאות</li>
<li>תרגול עצמי: עשרה תרגולים עם פתרון מלא, כולל תרגיל מסכם</li>
</ul>{rec(4, "26.11.2026")}</div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-4/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS4)} שקפים, {n(NX4)} גיליונות Excel חיים ושאלות ליד הנתונים, מהקל אל הכבד.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-4/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: כל רכיב, כל טבלה, השאלות והפתרונות, ומילון מושגים.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-4.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול של מפגש 4 (Excel)</b><span class="d">כל {n(NX4)} הגיליונות של המצגת, באותן כתובות תאים. התאים הצהובים ריקים.</span></span></a>
<a class="lk r" href="materials/practice-4-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות של מפגש 4 (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
{bk(4)}
</div>
</div>
{SOLVE4}
</article>
<article class="lec" id="lesson-5">
<div class="lec-head"><div class="lec-n">5</div><div><h3>יחסי הנזילות</h3><div class="sub">מפגש {n(5)} · {n("3.12.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>מאיה, עורכת וידאו עצמאית: רווחית, ובאוברדרפט. מה זה ״שוטף + 90״</li>
<li>היחס השוטף של גל הפקות, חברות מדיה אמיתיות, וייפוי של היחס לפני יום המאזן</li>
<li>יחס מהיר ויחס מזומן: שלושה עסקים עם אותו יחס שוטף</li>
<li>מה למדנו: שלושה יחסים, מתי כל אחד חשוב ומתי פחות, וכרטיס כיס</li>
<li>תרגול עצמי: שישה תרגולים עם פתרון מלא</li>
</ul>{rec(5, "3.12.2026")}</div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-5/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS5)} שקפים, {n(NX5)} גיליונות Excel חיים ושאלות ליד הנתונים, מהקל אל הכבד.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-5/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: כל יחס, כל טבלה, השאלות והפתרונות, ומילון מושגים.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-5.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול של מפגש 5 (Excel)</b><span class="d">כל {n(NX5)} הגיליונות של המצגת, באותן כתובות תאים. התאים הצהובים ריקים.</span></span></a>
<a class="lk r" href="materials/practice-5-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות של מפגש 5 (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
{bk(5)}
</div>
</div>
{SOLVE5}
</article>
<article class="lec" id="lesson-6">
<div class="lec-head"><div class="lec-n">6</div><div><h3>כמה באמת ייגבה: גבייה יחסית ודיפרנציאלית</h3><div class="sub">מפגש {n(6)} · {n("10.12.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>רענון: אותו יחס שוטף בשלושה עסקים, ואיך משווים יחס מהיר בין חברות: ערך היחס, והסיכון שבמלאי</li>
<li>גבייה יחסית ודיפרנציאלית, לאט ומאפס: אחוז גבייה, אחוז מימוש, ויחס שוטף מציאותי</li>
<li>שלושת היחסים של מפגש 5 כאחוזים קבועים, ושלושה עסקים בגיליון</li>
<li>מאיפה באים האחוזים: גיול לקוחות, ניסיון העבר, IFRS 9 ו-IAS 2</li>
<li>סקולסטיק ו״צמרמורת״ (להעשרה, לא למבחן), ויחס המזומן של חברות מדיה</li>
<li>מה למדנו, כרטיס כיס, ותרגול עצמי: שישה תרגולים עם פתרון מלא</li>
</ul>{apol6(sn(SL6, "s-col8"), sn(SL6, "m-r3"))}{rec(6, "10.12.2026")}</div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-6/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS6)} שקפים, {n(NX6)} גיליונות Excel חיים ושאלות ליד הנתונים, מהקל אל הכבד.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-6/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד, כולל ההסברים המפורטים לשקפים 15 עד 20.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-6.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול של מפגש 6 (Excel)</b><span class="d">כל {n(NX6)} הגיליונות של המצגת, באותן כתובות תאים. התאים הצהובים ריקים.</span></span></a>
<a class="lk r" href="materials/practice-6-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות של מפגש 6 (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
{bk(6)}
</div>
</div>
{SOLVE6}
</article>
<article class="lec" id="lesson-7">
<div class="lec-head"><div class="lec-n">7</div><div><h3>ימי לקוחות, ימי ספקים ומחזור המזומנים</h3><div class="sub">מפגש {n(7)} · {n("17.12.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>רענון: סיכום, ומפת החלטה שלוחצים עליה: איזה יחס עונה על איזו שאלה, ומה עוד חסר: מתי</li>
<li>ימי לקוחות וימי ספקים, חוק מוסר תשלומים, והפער שהחברה מממנת</li>
<li>ימי מלאי ומחזור המזומנים על ציר הזמן</li>
<li>גל הפקות בבנק: כל היחסים לשתי שנים, ומתי אין פער לממן</li>
<li>תרגול עצמי: סולם של חמש מדרגות, עם פתרון מלא</li>
</ul>{rec(7, "17.12.2026")}</div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-7/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS7)} שקפים, {n(NX7)} גיליונות Excel חיים ושאלות ליד הנתונים, מהקל אל הכבד.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-7/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-7.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול של מפגש 7 (Excel)</b><span class="d">כל {n(NX7)} הגיליונות של המצגת, באותן כתובות תאים. התאים הצהובים ריקים.</span></span></a>
<a class="lk r" href="materials/practice-7-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות של מפגש 7 (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
{bk(7)}
</div>
</div>
{SOLVE7}
</article>
<article class="lec" id="lesson-8">
<div class="lec-head"><div class="lec-n">8</div><div><h3>חזרה ותרגול למבחן</h3><div class="sub">מפגש {n(8)} · {n("24.12.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>חמש שאלות פתוחות גדולות ב-Excel, שיחד מקיפות את כל נושאי מפגשים {n(1)} עד {n(7)}</li>
<li>מעסקאות לטבלת הזהות, לדוח רווח והפסד ולמאזן</li>
<li>מיון יתרות, חילוץ העודפים, ניתוח אנכי ומבנה המאזן</li>
<li>שנה מול שנה: ניתוח אופקי, שלושת יחסי הנזילות, ושלוש פעולות</li>
<li>גיל החוב, אחוזי גבייה, יחס שוטף מציאותי וחוק מוסר תשלומים</li>
<li>פגישה בבנק: חילוץ נתונים, מחזור המזומנים, מקורות ושימושים והמלצה</li>
</ul>{stop8(sn(SL8, "x1r"), sn(SL8, "p-3"), sn(SL8, "w1"))}{rec(8, "24.12.2026")}</div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-8/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS8)} שקפים: חמש שאלות גדולות, לוחות שבהם המספרים עוברים למקומם, גיליונות Excel חיים, וקישור לשקף המתאים מהמפגשים הקודמים.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-8/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-8.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול של מפגש 8 (Excel)</b><span class="d">חמש השאלות ב-{n(17)} גיליונות, כמו במבחן: הנתונים מלאים, והתאים הצהובים ריקים.</span></span></a>
<a class="lk r" href="materials/practice-8-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות של מפגש 8 (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
<div class="grp"><h5>4. שאלות לדוגמא בסגנון בחינה למחצית הראשונה של הקורס</h5>
<p style="margin:0 0 10px">מי שלא התחבר לפתרון ההדרגתי במצגת, ורוצה לראות איך עונים בפועל, שאלון מול פתרון, יכול להיעזר בקבצים האלה. אלה בדיוק חמש השאלות של המצגת, מסודרות ברצף.</p><div class="links">
<a class="lk s" href="materials/exam-style-questions.pdf" target="_blank" rel="noopener"><span class="e">📝</span><span><b>השאלון (PDF)</b><span class="d">חמש השאלות המלאות, עם הנתונים, הנדרש והניקוד.</span></span></a>
<a class="lk r" href="materials/exam-style-solutions-short.pdf" target="_blank" rel="noopener"><span class="e">✅</span><span><b>פתרון קצר (PDF)</b><span class="d">מה שמצופה לראות בתשובה.</span></span></a>
<a class="lk r" href="materials/exam-style-solutions-full.pdf" target="_blank" rel="noopener"><span class="e">🔎</span><span><b>פתרון מלא ומנומק (PDF)</b><span class="d">צעד אחר צעד, עם הסבר לכל מספר.</span></span></a>
</div></div>
</div>
</div>
{SOLVE8}
</article>
<article class="lec" id="lesson-9">
<div class="lec-head"><div class="lec-n">9</div><div><h3>חזרה ותרגול למבחן: שאלות 2 ו-3</h3><div class="sub">מפגש {n(9)} · {n("31.12.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>ממשיכים בדיוק מהמקום שבו עצרנו במפגש {n(8)}: אחרי החלק המספרי של שאלה {n(1)}</li>
<li>שאלה {n(2)}: ממיינים {n(19)} יתרות, מחלצים את העודפים, ומחשבים אחוזים ויחסים</li>
<li>שאלה {n(3)}: שנה מול שנה, שלושת יחסי הנזילות, ושלוש פעולות שמשנות אותם</li>
<li>שאלה {n(4)}: קוראים את השאלה ופותחים אותה. הפתרון: במפגש {n(10)}</li>
</ul>{stop9()}{rec(9, "31.12.2026")}</div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-9/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS9)} שקפים. בכל שאלה: תרשים זרימה ופתרון שהעיפרון מצייר צעד אחר צעד, הגדרות בצד, ו-{n(NX9)} גיליונות Excel שפותרים בתוך השקף. בכל לוח אפשר גם להקליד תשובה ולקבל משוב.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-9/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-9.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול של מפגש 9 (Excel)</b><span class="d">שאלות {n(2)} ו-{n(3)}, {n(7)} גיליונות: הנתונים מלאים, והתאים הצהובים ריקים.</span></span></a>
<a class="lk r" href="materials/practice-9-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות של מפגש 9 (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
</div>
</div>
{SOLVE9}
</article>
<article class="lec" id="lesson-10">
<div class="lec-head"><div class="lec-n">10</div><div><h3>חזרה ותרגול למבחן: שאלות 4 ו-5</h3><div class="sub">מפגש {n(10)} · {n("7.1.2027")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור <span class="draft">טיוטה</span></h4><ul class="learn">
<li>ממשיכים מהמקום שבו עצרנו במפגש {n(9)}: שאלה {n(4)}, מההתחלה ועם כל הנתונים</li>
<li>שאלה {n(4)}: גיל החוב, כמה באמת ייגבה, ומה המועד שבחוק</li>
<li>שאלה {n(5)}: יתרות שנמחקו, מחזור המזומנים, מקורות ושימושים, והמלצה לבנק</li>
<li>ארבע תשובות במילים, לשאלות {n(2)} עד {n(5)}, ומחוון לבדיקה עצמית</li>
</ul>{rec_wait(10, "7.1.2027")}</div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-10/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור (טיוטה)</b><span class="d">{n(NS10)} שקפים. בכל שאלה: תרשים זרימה ופתרון שהעיפרון מצייר צעד אחר צעד, הגדרות בצד, ו-{n(NX10)} גיליונות Excel שפותרים בתוך השקף. בכל לוח אפשר גם להקליד תשובה ולקבל משוב.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-10/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF, טיוטה)</b><span class="d">כל תוכן המצגת במסמך אחד.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-10.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול של מפגש 10 (Excel)</b><span class="d">שאלות {n(4)} ו-{n(5)}, {n(6)} גיליונות: הנתונים מלאים, והתאים הצהובים ריקים.</span></span></a>
<a class="lk r" href="materials/practice-10-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות של מפגש 10 (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
</div>
</div>
{SOLVE10}
</article>
<h2 class="sec" style="margin-top:36px">הנושאים הבאים</h2>
<ul class="ups">{ups}</ul>
</section>
<footer>ד״ר שי צבאן · פניות במייל: <a href="mailto:shay.tsaban@gmail.com">shay.tsaban@gmail.com</a>, עם שם המוסד ושם הקורס</footer>
</main>
</body>
</html>
'''
assert '—' not in page and '־' not in page
open(os.path.join(H, '..', 'index.html'), 'w', encoding='utf8').write(page)
print('hub', len(page))
