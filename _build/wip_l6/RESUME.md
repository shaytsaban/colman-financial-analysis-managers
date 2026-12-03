# Meeting 6 rework: where it stopped (3.12.2026)

Done and on disk (not built yet, not tested):
- content_l6o.py: helpers (mic toon, STU studios, FUNDBAR, GBAR, CUSH), title, route, part 1 (studios hook).
- content_l6v.py: REAL6 figures, parts 2 (leverage) and 3 (interest coverage).
- content_a.py: lesson 6 now also loads content_l5v.py (toons news, camera...).

In wip_l6/ (pieces of the new content_l6y.py, not assembled):
- p4.py: part 4 start (o-r1, o-r2, s-lever, s-rr-def, x-pod, s-roe-real).
- p4b.py: s-roe-trap, m-r1..3, part 5 start (s-dup-idea, s-dup-real, x-dup).
- content_l6y.old.py, content_l6t.old.py: the old draft (content_l6y.py in _build is still the OLD one).

Still to do:
1. Assemble content_l6y.py: p4 + old lines 14-27 (o-p2, o-p3) + p4b + old 29-37 and 44-48 (Noa s-dup, fix kick)
   + m-u1 (NYT vs Spotify) + old 66-76 (m-p2, m-p3) + part 6 opener + old 87-123 (market; rename פולי זהב to an invented media group)
   + old 134-151 (s-read, m-dec) + old 152 and 159-163 (m-warn) + new s-learn6 table + new pocket card.
2. content_l6t.py: renumber, add studio rate-rise sheet, ROE error hunt (Spotify), WBD reading MC.
3. New deck_l6.css loaded only for LESSON>=6 (build_deck.py L4CSS) with fbc/fb-*, cush/cu-*, gbar, sig4, dp3/dpc/dp-x/dp-eq.
4. Glossary: add 'lev', 'fdebt' in content_g.py.
5. LMETA[6] title 'חוב ורווחיות: מי מממן, וכמה זה מניב'; build, test_deck, shots; summary, xlsx, booklet, hub; PLAN_L6.md; commit, push.
Netflix fact: the Warner deal collapsed 26.2.2026 (Paramount's offer deemed superior; CNBC). Deck tells it that way.
