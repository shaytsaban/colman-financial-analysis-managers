# Meeting 2, rebuilt 2026-11-12 after Shay's review of the draft ("מהפכה במערך השיעור"):
# a short, animated recap of meeting 1; only the critical principles of why statements exist and who requires them; a case that leads to
# the main subject; then the balance sheet in depth and the expanded accounting identity (content_l2b), the statements built from it,
# and a second full exercise (content_l2c). Everything else of the old draft moved to meeting 3 (content_l3*).
SL.append(dict(id='s-title', title='פתיחה', kind='title', part=None, h='מעסקאות לדוחות כספיים', body='', cls='', kick=None))

ROUTE = [(1, 'רענון: מה למדנו במפגש 1', 'פעילות, רווח והפסד, מאזן', 'כ-10 דקות'),
         (2, 'המאזן לעומק', 'לכל נכס יש מקור מימון', 'כ-30 דקות'),
         (3, 'רווח והפסד בתוך ההון', 'הטבלה המורחבת: הכנסות והוצאות', 'כ-30 דקות'),
         (4, 'תרגול עצמי: גלידריית תמר', 'טבלת הזהות, לבד, בשלושה שלבים', 'לתרגול עצמי')]
S('s-route', 'מסלול המפגש', 'מסלול המפגש',
  '<p class="lead">' + TX('רענון קצר, ואז העיקר: איך כל עסקה נרשמת בזהות החשבונאית, עמודה לכל חשבון, כולל הכנסות והוצאות.' + (' לחצו על חלק כדי לעבור אליו.' if MODE == 'deck' else '')) + '</p><div class="route r4">'
  + ''.join(rcard(n, t, d, m, f'p-{n}') for n, t, d, m in ROUTE) + '</div>'
  + BAND('note', 'הדקות הן הערכה. קפה נועה בע״מ וגלידריית תמר בע״מ הן דוגמאות שהומצאו להמחשה, וכל המספרים להמחשה בלבד.'), kick='לפני שמתחילים')

# ================================================================ part 1: recap of meeting 1, animated (Shay: very nice, gradual, with pictures)
opener(1, 'רענון: מה למדנו במפגש 1', 'שאלת החלק: מה צריך לדעת על חברה, ובאיזה דוח זה כתוב?',
       ['הפעילות: הכנסות, הוצאות ורווח', 'דוח רווח והפסד: הסרט של השנה', 'המאזן: התמונה ליום אחד', 'שוטף ולא שוטף: השאלה היא שנה אחת'], 10)

_profit = ('<table class="tbl2 stmt mini">'
           '<tr><td>הכנסות</td><td class="amt"><span class="n">504,000</span></td></tr>'
           '<tr><td>הוצאות</td><td class="amt">' + PAREN('411,600') + '</td></tr>'
           '<tr class="tot"><td><b>רווח: מה שנשאר</b></td><td class="amt"><b class="n">92,400</b></td></tr></table>')
S('r-act', 'רענון: הפעילות', 'רענון 1: מה צריך לדעת על חברה? מה היא עושה',
  '<div class="sc3">'
  + ST(2, '<div class="scard inc"><div class="sc-h">הכנסות (Revenue)</div><p>' + TX('שווי הפעילות העסקית יוצרת הערך שבוצעה בתקופת הדיווח: קפה ומאפים שנמכרו, וקייטרינג לחברה שכנה.') + '</p><div class="sc-n"><span class="n">504,000</span></div><i class="sc-ar"></i></div>', cls='slideR')
  + POP(1, '<div class="sc-co">' + _svg(TOONS['cup']) + '<b>קפה נועה בע״מ</b><span>שנת 2026</span></div>')
  + ST(3, '<div class="scard exp"><div class="sc-h">הוצאות (Expenses)</div><p>' + TX('היקף השירותים או המשאבים שנצרכו: פולים וחלב, שכר, שכר דירה, פרסום, ריבית ומס.') + '</p><div class="sc-n">' + PAREN('411,600') + '</div><i class="sc-ar"></i></div>', cls='slideL')
  + '</div>'
  + '<div class="row eq2 top sc3b">' + ST(4, _profit, cls='card') + BAND('dg', 'הרווח הוא ההפרש. הוא שייך לבעלים, ולכן, כפי שנראה היום, הוא מגדיל את ההון העצמי.', 5) + '</div>', kick='חלק 1 · רענון')

_m = ['ינו׳', 'פבר׳', 'מרץ', 'אפר׳', 'מאי', 'יוני', 'יולי', 'אוג׳', 'ספט׳', 'אוק׳', 'נוב׳', 'דצמ׳']
_film = '<div class="film">' + ''.join(f'<span>{x}</span>' for x in _m) + '</div>'
_is = [(2, 'הכנסות ממכירות', '504,000', 0, 'מה נמכר בשנה'),
       (3, 'עלות המכירות', PAREN('228,000'), 0, 'כמה עלה מה שנמכר'), (3, 'רווח גולמי', '276,000', 1, ''),
       (4, 'הוצאות מכירה ושיווק', PAREN('30,000'), 0, 'כמה עלתה הפעילות סביב המכירה'), (4, 'הוצאות הנהלה וכלליות', PAREN('120,000'), 0, ''), (4, 'רווח תפעולי', '126,000', 1, ''),
       (5, 'הוצאות מימון', PAREN('6,000'), 0, 'כמה עלה הכסף שלווינו'), (5, 'רווח לפני מסים על ההכנסה', '120,000', 1, ''),
       (6, 'מסים על ההכנסה', PAREN('27,600'), 0, 'החלק של המדינה'), (6, 'רווח נקי', '92,400', 1, 'מה שנשאר לבעלים')]
_rows = ''.join(ST(n, f'<td>{"<b>" + l + "</b>" if t else l}</td><td class="amt">{a if a.startswith("<") else "<span class=n>" + a + "</span>"}</td><td class="why">{TX(w)}</td>', 'tr', 'tot' if t else '') for n, l, a, t, w in _is)
S('r-film', 'רענון: דוח רווח והפסד', 'רענון 2: דוח רווח והפסד הוא סרט של שנה שלמה',
  '<div class="row filmrow">' + ST(1, '<div class="filmh">🎬 ' + TX('מ-1.1.2026 ועד 31.12.2026: כל מה שקרה בפעילות, לפי קטגוריות') + '</div>' + _film, cls='wipe') + '</div>'
  + '<table class="tbl2 stmt isr"><tr><th>קפה נועה בע״מ: דוח רווח והפסד לשנת 2026</th><th>ש״ח</th><th>מה השורה מספרת</th></tr>' + _rows + '</table>'
  + BAND('note', 'מספר בסוגריים מופחת. כל רווח הוא הסכום של כל מה שמעליו.', 7), kick='חלק 1 · רענון')


def _blk(n, lab, amt, cls, flex):
    return ST(n, f'<b>{lab}</b><span class="n">{amt}</span>', cls=f'blk {cls}" style="flex:{flex} 1 0')


S('r-photo', 'רענון: המאזן', 'רענון 3: המאזן הוא תמונה של יום אחד',
  '<div class="snap"><div class="snaph">📸 ' + TX('קפה נועה בע״מ: הדוח על המצב הכספי ליום 31.12.2026') + '</div><div class="towers">'
  + '<div class="tower"><div class="tw-h">נכסים: מה יש לחברה</div><div class="tw-b">'
  + _blk(1, 'מזומן', '81,400', 'ca', 81400) + _blk(1, 'לקוחות', '12,000', 'ca', 12000) + _blk(1, 'מלאי', '8,000', 'ca', 8000) + _blk(2, 'ציוד וריהוט', '120,000', 'nca', 120000)
  + '</div></div>' + POP(6, '<div class="eqs">=</div>', 'eqw')
  + '<div class="tower"><div class="tw-h">מקורות: מי מימן את הנכסים</div><div class="tw-b">'
  + _blk(3, 'ספקים', '9,000', 'cl', 9000) + _blk(3, 'הוצאות לשלם', '2,500', 'cl', 2500) + _blk(4, 'הלוואה מהבנק', '37,500', 'ncl', 37500)
  + _blk(5, 'הון מניות', '80,000', 'eqb', 80000) + _blk(5, 'עודפים', '92,400', 'eqb', 92400) + '</div></div>'
  + '<div class="twleg">' + ST(1, '<span class="lgd ca"></span>נכסים שוטפים', 'div') + ST(2, '<span class="lgd nca"></span>נכסים לא שוטפים', 'div') + ST(3, '<span class="lgd cl"></span>התחייבויות שוטפות', 'div')
  + ST(4, '<span class="lgd ncl"></span>התחייבויות לא שוטפות', 'div') + ST(5, '<span class="lgd eqb"></span>הון עצמי', 'div') + POP(6, '<div class="twtot"><span class="n">221,400</span> = <span class="n">221,400</span></div>') + '</div>'
  + '</div></div>'
  + BAND('dg', '[[equity|ההון העצמי]] הוא מקור מימון, לא כסף בקופה: 172,400 הם החלק של הבעלים במימון הנכסים.', 7), kick='חלק 1 · רענון')

_chip = lambda n, t, s, k: ST(n, f'<b>{TX(t)}</b><span>{TX(s)}</span>', cls=f'rchip {k}')
S('r-ruler', 'רענון: שוטף ולא שוטף', 'רענון 4: שוטף או לא שוטף? השאלה היא שנה אחת',
  '<div class="ruler">'
  + '<div class="rz z1">' + _chip(2, 'לקוחות 12,000', 'הקייטרינג ישולם בינואר', 'a') + _chip(3, 'מלאי 8,000', 'יימכר בשבועות הקרובים', 'a') + '</div>'
  + '<div class="rz z2">' + _chip(4, 'ציוד וריהוט 120,000', 'ישמש שנים', 'a') + '</div>'
  + ST(1, '<div class="rline"><span class="t0">היום: 31.12.2026</span><span class="t1">בעוד שנה: 31.12.2027</span><span class="t2">ומעבר לשנה</span></div>', cls='wipe rl')
  + '<div class="rz z1 low">' + _chip(2, 'ספקים 9,000', 'נשלם בעוד 30 יום', 'l') + _chip(3, 'הוצאות לשלם 2,500', 'החשמל של דצמבר, בינואר', 'l') + '</div>'
  + '<div class="rz z2 low">' + _chip(4, 'הלוואה מהבנק 37,500', 'תיפרע בעוד שלוש שנים', 'l') + '</div>'
  + '</div>'
  + '<div class="row eq2 top">' + DEF('שוטף (Current)', 'נכס שיהפוך למזומן, או התחייבות שתיפרע, בתוך שנה מיום המאזן.', 'לקוחות שישלמו בינואר, ספק שנשלם לו בעוד 30 יום.', n=5, trm='curA')
  + DEF('לא שוטף (Non-current)', 'נכס שישמש את החברה יותר משנה, או התחייבות שתיפרע אחרי יותר משנה.', 'מכונת האספרסו, וההלוואה שתיפרע בעוד שלוש שנים.', n=6, trm='ncurA') + '</div>', kick='חלק 1 · רענון')
