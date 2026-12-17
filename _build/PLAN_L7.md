# Meeting 7 (DRAFT, 17.12.2026): when does the money come back

Built on 10.12.2026 from the part of meeting 6 that the class did not reach (it stopped at slide 20). Same thread and companies:
הוצאת דפים, the three businesses, גל הפקות. Styles: deck_l6.css (LESSON >= 6); helpers: content_x6.py.

1. **Recap** (content_l7o.py): Dapim with four sets of percentages (NARROW with chips: 1.50, 0.75, 0.15, 0.84), then the three
   businesses on paper and in reality (PAIRBAR) and the question of the day: when.
2. **Customer and supplier days** (content_l7d.py, was content_l6d part 3): Gal 2026, the payment law, the gap, x-days, media DSO.
3. **Cash cycle** (content_l7d.py, was part 4): Dapim inventory days, the cycle on a time axis, real cycles, negative cycles, x-ccc.
4. **Gal at the bank** (content_l7g.py, was part 5): x-g7, signals, Noa, what we learned (s-learn7, without the realistic current
   ratio row), pocket card s-pocket7 (days formulas with Gal's numbers, who finances whom).
5. **Self practice** (content_l7t.py): five exercises (sorter of five tools, ad agency, bookshop, same current ratio, Amit's error).

Booklet after meeting 7: 3-2. Next: debt and returns, meeting 8.

## Review round, 15.12.2026 (Shay: "תשפר פדגוגית את השיעור ... הנפשות יותר יפות, אלמנטים חזותיים, פדגוגיה, עניין")

Scope: meeting 7 only (the next lesson). New files, gated: `deck_l7.css` (LESSON >= 7), `deck_l7.js` (LESSON >= 7), `content_x7.py`
(exec'd by meeting 7). Meetings 1 to 6 rebuild byte-identical; meeting 8 (draft) picks up the layer and passes test_deck.

- **Recap = two slides** (Shay's rule of 15.12): s-rec6 summary, then s-rec6b = `DMAP`, a decision map the students click through
  (five questions on Dapim light the path to current / realistic / quick / cash ratio; the fifth, "ומתי?", leads to today's topic).
- **Animation layer:** numbers count up when they appear on a click (ONE cards and results, ONES); timelines grow along the axis
  in time order (CYCLE_TL, GAPTL, WAITBAR), the self-financed gap pulses; decision-map paths draw step by step.
- **s-ccc fixed:** the label "אשראי מהספק: 50 יום" spilled out of its bar; long labels now sit after the bar (CYCLE_TL).
- **x-ccc moved** right after s-ccc: the Dapim sheet while the timeline is fresh.
- **s-neg = `RACE`:** who pays first, on a day axis, one company per click (Netflix 16 in / 78 out, Gal 91 / 73, Scholastic ~195 / ~76,
  rounded), Shufersal (about minus 30) in the band. No unverified Shufersal components are drawn.
- **Memes** (`MEME`, deck only): s-law (the freelancer and "שוטף + 90"), s-g7 (the banker).
- **s-g7read:** a drawn direction chip per row (one green, four red, one grey). **s-signals:** stamps "יש / אין אצל גל" (three signals).
- **Practice = ladder** (`STAIRS` on s-hw7), reordered easy to hard: 1 sorter, 2 Amit's error (now with a contrast row and a
  step-by-step popup), 3 ad agency, 4 bookshop, 5 judgment; each kick says "מדרגה k מתוך 5".
- m-cc2 explains why 140 + 55 − 76 gives 119 and not 118 (rounded components).
- **Hostile-student pass (15.12), fixed:** "שוטף + 90" defined (90 to 120 days from the invoice), no more "בדיוק"; s-law: ריבית פיגורים
  after THREE MONTHS (was "30 יום"), checked on כל זכות (updated 22.9.2026), link on the slide; what-ifs now move ALL customers
  (x-days, t-3), not one client; Gal 2027 bank credit 80 to 150 and accrued expenses 100 to 100 (was 230 and 20: an unexplained drop),
  so "the cash and the bank financed the gap"; m-g1 explains the ratio by growth rates (50% vs 37.5%); m-d2 adds that the current ratio
  would even rise to 1.74; tied money counted at cost (why: the profit has not left the till); Noa's cycle is short but positive;
  sorter row 2 = the freelancer's own customer days; t-4 says "90 אלפי ש״ח"; t-3 says revenue includes media; negative days written
  "−62" (U+2212) so the minus sits on the left inside the LTR number run; route minutes match the openers; chip "כל חישוב נפתר ב-Excel".
  Left as is: Dapim's "90% within two months" vs 73 customer days (meeting 6's taught framing), and story dates 31.12.2026.

## 17.12.2026 morning: active round ("יותר אקטיבי ופחות מצגתי ... ותשפר פדגוגיה")
All new helpers sit in content_x7.py (deck only, PDF mode returns ''), CSS and JS in deck_l7.css / deck_l7.js (LESSON >= 7).
- **GUESS** (commit before the number): o-dso (how long until the customers pay?), s-law (may a ministry pay on day 60 if both signed?),
  s-neg (whose cash comes in before it goes out?). **TRY** (compute alone, result-only check, cue on the first miss, answer on the
  second): o-dpo (73), o-dio (125). Both float over the part still hidden (`.flw`, zero height) and leave at the first click, so the
  layout and autofit are unchanged.
- **lab-ccc** (new, after x-ccc): three sliders (inventory, customer, supplier days), a live day axis, the cycle, the money tied
  (publisher only: 148 days, about 178), and three challenges that tick themselves (Dapim under 100; Gal pays freelancers after 30;
  make Gal's cycle negative). Gal's preset shows days only (18 vs the 18.25 on s-gap would give 54 vs 55).
- **s-g7read:** each row asks 👍 / 👎 / 😐 before its chip, and "מה זה אומר" stays hidden until the row is voted.
- **s-signals:** each card asks "יש אצל גל / אין" where the stamp will land; the stamp comes with the vote (or at the old step).
- **x-exit** (new, end of part 4): exit ticket, three TRY + one GUESS, invented "קוביה" and a designer, labelled; in the PDF a table
  with worked answers. Autofit measures with every answer open (`.slide.afm .ty-why`), so an answered ticket still fits.
