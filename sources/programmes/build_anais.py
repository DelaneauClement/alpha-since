# PDF du programme personnel d'Anaïs (10 décembre 2026) : soulevé de terre et chaîne postérieure, 12 semaines.
# Charte et structure de Alpha_Seance_Ervine.pdf (via les outils de build_gainage.py), données de prog-data.js.
# Usage : python3 build_anais.py   → sources/programmes/Alpha_anais.pdf
import os, json, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
D = json.loads(subprocess.check_output(['node', '-e', "process.stdout.write(JSON.stringify(require('%s/prog-data.js')))" % ROOT]))
EX = D['EX']
PG = [p for p in D['PROGS'] if p['slug'] == 'anais'][0]
OUTFILE = os.path.join(HERE, 'Alpha_anais.pdf')
URL = 'alphasince.fr/programme/%s/%s' % (PG['slug'], PG['jeton'])

src = open(os.path.join(HERE, 'build_gainage.py'), encoding='utf8').read()
src = src.split('# ---------------------------------------------------------------- données partagées avec le site')[0]


def b(s):
    return s.replace('’', "'")


def build(out, npages):
    g = {'__file__': os.path.join(HERE, 'build_gainage.py')}
    s = src.replace("OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'Alpha_Defi_gainage_30_jours.pdf')", 'OUT = %r' % out)
    s = s.replace("DOC = 'Défi gainage 30 jours'", "DOC = 'Programme Anaïs'")
    s = s.replace('NPAGES = 10', 'NPAGES = %d' % npages)
    s = s.replace("c.setTitle('Alpha Since - Défi gainage 30 jours')", "c.setTitle('Alpha Since - Programme Anaïs')")
    s = s.replace("c.setSubject('30 jours pour un tronc solide, à la maison, sans matériel')", "c.setSubject(%r)" % b(PG['accroche']))
    exec(s, g)
    n = pages(g)
    g['c'].save()
    return n


def pages(g):
    c, text, rrect, para, bullets, footer, header_small, section, stat_cards, num_card, band, page_bg = [g[k] for k in (
        'c', 'text', 'rrect', 'para', 'bullets', 'footer', 'header_small', 'section', 'stat_cards', 'num_card', 'band', 'page_bg')]
    H, W, MX, CW, RIGHT = g['H'], g['W'], g['MX'], g['CW'], g['RIGHT']
    INK, CREAM, KHAKI, OLIVE, SAND, INK3, YEL, WHITE = [g[k] for k in ('INK', 'CREAM', 'KHAKI', 'OLIVE', 'SAND', 'INK3', 'YEL', 'WHITE')]
    from reportlab.pdfbase.pdfmetrics import stringWidth
    from reportlab.graphics.barcode import qr
    from reportlab.graphics.shapes import Drawing
    from reportlab.graphics import renderPDF
    from reportlab.lib.colors import HexColor
    st = {'n': 0, 'y': 0, 'label': ''}
    LIMIT = 778

    def new_page(label, title=None, meta=None):
        if st['n']:
            footer(st['n']); c.showPage()
        st['n'] += 1; st['label'] = label
        page_bg(); header_small(label)
        st['y'] = 94
        if title:
            section(94, title, meta); st['y'] = 130

    def need(h, label=None, title=None, meta=None):
        if st['y'] + h > LIMIT:
            new_page(label or st['label'], title, meta)

    def table(cols, head, rows, size=9.5, zebra=True, bold_first=True):
        ws = [CW * f for f in cols]
        def row_h(cells, fs):
            return max(para(0, 0, w - 12, cl, size=fs, leading=fs * 1.32, draw=False) for w, cl in zip(ws, cells)) + 10
        def draw_head():
            hh = row_h(head, size - 0.5)
            rrect(MX, st['y'], CW, hh, 6, INK)
            x = MX
            for w, cl in zip(ws, head):
                para(x + 6, st['y'] + 5, w - 12, '<b>%s</b>' % cl, size=size - 0.5, leading=(size - 0.5) * 1.32, color=CREAM)
                x += w
            st['y'] += hh
        need(row_h(head, size) + row_h(rows[0], size) + 4)
        draw_head()
        for i, r in enumerate(rows):
            rh = row_h(r, size)
            if st['y'] + rh > LIMIT:
                new_page(st['label']); draw_head()
            c.setFillColor(WHITE if (i % 2 == 0 or not zebra) else HexColor('#F3F1D9'))
            c.rect(MX, H - st['y'] - rh, CW, rh, fill=1, stroke=0)
            c.setStrokeColor(SAND); c.setLineWidth(0.6); c.line(MX, H - st['y'] - rh, RIGHT, H - st['y'] - rh)
            x = MX
            for k, (w, cl) in enumerate(zip(ws, r)):
                para(x + 6, st['y'] + 5, w - 12, ('<b>%s</b>' % cl) if (k == 0 and bold_first) else cl, size=size, leading=size * 1.32)
                x += w
            st['y'] += rh
        st['y'] += 10

    def p(html, size=10.5, leading=15, color=INK, gap=10):
        h = para(MX, st['y'], CW, html, size=size, leading=leading, color=color, draw=False)
        need(h + 4)
        para(MX, st['y'], CW, html, size=size, leading=leading, color=color)
        st['y'] += h + gap

    def dur(s):
        return ('%d min' % (s // 60) if s % 60 == 0 else '%d min %d' % (s // 60, s % 60)) if s >= 60 else '%d s' % s

    plan = PG['plan']
    W1, W5, W9 = plan[0], plan[4], plan[8]

    # ---------------------------------------------------------- 1 · couverture
    st['n'] = 1
    page_bg()
    c.setFillColor(KHAKI); c.rect(0, H - 72, W, 72, fill=1, stroke=0)
    lh = 58; lw = lh * 736 / 616.0
    c.drawImage(g['LOGO'], (W - lw) / 2, H - 7 - lh, lw, lh, mask='auto')
    c.setFillColor(INK); c.rect(0, H - 72 - 262, W, 262, fill=1, stroke=0)
    c.setFillColor(YEL); c.rect(MX, H - 107 - 2, 26, 2, fill=1, stroke=0)
    text(80, 105, 'BE READY WHERE IT ALL BEGINS', 'Carlito-Bold', 8.5, CREAM, cs=1.75)
    text(MX, 124, 'PROGRAMME', 'BS', 46, CREAM)
    text(MX, 166, 'ANAÏS.', 'BS', 46, YEL)
    para(MX, 221, 470, b(PG['accroche']), size=13, leading=19, color=CREAM)
    x = MX
    for i, lab in enumerate(['Pour Anaïs', '12 semaines', '3 séances par semaine', 'Séance guidée']):
        w = stringWidth(lab, 'Carlito-Bold', 10.5) + 22
        if i == 0:
            rrect(x, 293, w, 22, 11, YEL); text(x + 11, 300, lab, 'Carlito-Bold', 10.5, INK)
        else:
            rrect(x, 293, w, 22, 11, INK, INK3); text(x + 11, 300, lab, 'Carlito-Bold', 10.5, CREAM)
        x += w + 7
    section(364, "TON PROGRAMME EN UN COUP D'ŒIL")
    stat_cards(400, [('12', 'semaines'), ('3', 'séances par semaine'), ('3', 'blocs de 4 semaines'), ('4', 'audits')])
    rrect(MX, 482, CW, 290, 14, INK)
    text(66, 503, 'Tes blocs', 'Carlito-Bold', 12.5, YEL)
    bx, bw, by = 134, RIGHT - 22 - 134, 527
    blocs = [('S1-4', 'FONDATION', '65 à 75 %'), ('S5-8', 'CHARGE', '75 à 85 %'), ('S9-12', 'CONSOLIDATION', '80 à 88 %')]
    for k, (sw, ph, pc) in enumerate(blocs):
        y = by + k * 52
        text(66, y + 14, sw, 'BS', 15, CREAM)
        last = k == 2
        ww = bw * (0.6 + 0.4 * (k + 1) / 3)
        rrect(bx, y, ww, 44, 6, YEL if last else KHAKI)
        fg = INK if last else CREAM
        text(bx + 12, y + 8, ph, 'BS', 15, fg)
        text(bx + 12, y + 27, 'Soulevé de terre ' + pc + ' du max', 'Carlito-Bold', 9.5, fg)
    para(66, 692, CW - 44, "<b>Le soulevé de terre est la base : il renforce toute la chaîne postérieure.</b> Le rowing et le tirage élastique complètent le dos, la course en zone 2 et le HIIT construisent le souffle. Les semaines 4 et 8 sont allégées, et un audit mesure tes progrès.", size=11.5, leading=16, color=CREAM)

    # ---------------------------------------------------------- 2 · avant de commencer
    new_page('AVANT DE COMMENCER', 'TES 3 RÈGLES', 'Elles valent pour tout le programme')
    y = st['y']
    y += num_card(y, 1, 'LA TECHNIQUE D\'ABORD', '', [
        "Au soulevé de terre comme au swing, le dos reste plat du début à la fin.",
        "Une douleur lombaire aiguë ou une perte de technique arrête la série : la technique passe avant la charge.",
        "Fais vérifier ton geste avant les premières séances lourdes."]) + 8
    y += num_card(y, 2, 'DES CHARGES EN POURCENTAGE', '', [
        "L'audit de départ donne ta charge pour 3 répétitions propres. Ton max estimé, c'est cette charge divisée par 0,93.",
        "Exemple : 60 kg pour 3 répétitions donne un max d'environ 65 kg. Au bloc 1 (65 à 75 %), tu travailles entre 42 et 48 kg, barre comprise.",
        "Les charges sont arrondies aux 2 kg, le plus petit écart avec une paire de disques de 1 kg. La séance guidée fait le calcul pour toi, et le refait après chaque audit. Pas encore d'audit ? Elle te fait trouver ta charge par paliers, dès ta première séance."]) + 8
    y += num_card(y, 3, 'LE BON EFFORT', '', [
        "En musculation, garde 1 ou 2 répétitions en réserve à la fin de chaque série.",
        "En course zone 2, tu dois pouvoir parler par phrases. Sinon, ralentis, même en marchant."]) + 14
    st['y'] = y
    need(70)
    st['y'] += band(st['y'], 'TON\nMATÉRIEL', b(PG['materiel'])) + 10

    # ---------------------------------------------------------- 3 · audit de départ
    new_page("L'AUDIT", "TON AUDIT DE DÉPART", 'Semaine 0, deux séances de 30 min')
    p("Le premier audit sert de référence : <b>il n'y a pas de seuil à atteindre</b>, on mesure d'où tu pars. Tu refais les mêmes tests en semaines 4, 8 et 12, dans les mêmes conditions.")
    table([0.2, 0.5, 0.3], ['Test', 'Protocole', "Ce qu'on note"], [
        ['Soulevé de terre', "Après l'échauffement, monte par paliers d'environ 10 % jusqu'à la charge que tu soulèves 3 fois proprement.", 'La charge, et la technique'],
        ['Tirage élastique', 'Bande la plus légère, tempo 2-0-2, arrêt à la première perte de technique.', 'Le nombre de répétitions propres, la couleur de la bande'],
        ['Gainage', 'Planche ventrale tenue.', 'Le temps, en secondes'],
        ['Course zone 2', '20 minutes en pouvant parler par phrases.', 'La fréquence cardiaque moyenne, si tu as une montre'],
        ['Mobilité', 'Squat profond et charnière de hanche, bâton sur la nuque.', 'La position atteinte, avec ou sans gêne']], size=10)
    need(160)
    section(st['y'] + 4, 'À CHAQUE AUDIT'); st['y'] += 40
    st['y'] += bullets(MX, st['y'], CW, [
        "<b>La charge ou les répétitions progressent</b> : tu passes au bloc suivant.",
        "<b>Rien ne progresse depuis le dernier audit</b> : baisse le volume de 20 %, change le tempo du tirage, puis refais l'audit.",
        "<b>Une douleur lombaire aiguë ou une perte de technique</b> arrête la série."], size=10.5) + 14
    table([0.4, 0.15, 0.15, 0.15, 0.15], ['Test', 'S0', 'S4', 'S8', 'S12'],
          [['Soulevé de terre, 3 rép. (kg)', '', '', '', ''], ['Tirage élastique (rép., bande)', '', '', '', ''], ['Planche (s)', '', '', '', ''], ['Course 20 min (bpm)', '', '', '', ''], ['Mobilité', '', '', '', '']], size=10.5, zebra=False)

    # ---------------------------------------------------------- 4 · séance guidée + semaine
    new_page('LA SÉANCE GUIDÉE', 'TA SÉANCE SUR TON TÉLÉPHONE')
    y = st['y']
    rrect(MX, y, CW, 168, 14, INK)
    qrw = qr.QrCodeWidget('https://' + URL)
    bb = qrw.getBounds(); qs = 128
    d = Drawing(qs, qs, transform=[qs / (bb[2] - bb[0]), 0, 0, qs / (bb[3] - bb[1]), 0, 0]); d.add(qrw)
    rrect(RIGHT - 18 - qs - 8, y + 16, qs + 16, qs + 16, 8, WHITE)
    renderPDF.draw(d, c, RIGHT - 18 - qs, H - (y + 24 + qs))
    text(MX + 18, y + 18, 'SCANNE, OUVRE TA SÉANCE, NOTE.', 'BS', 17, YEL)
    para(MX + 18, y + 46, CW - 36 - qs - 30, "Elle calcule tes charges en kilos à partir de ton audit, lance le chrono de repos et enchaîne les tours du HIIT avec un bip à chaque changement. Elle garde ton carnet et te dit où reprendre après une pause.", size=10.5, leading=15, color=CREAM)
    text(MX + 18, y + 132, URL, 'Carlito-Bold', 10, CREAM)
    text(MX + 18, y + 148, "Ajoute la page à ton écran d'accueil : elle se lance comme une appli.", 'Carlito', 9.5, SAND)
    st['y'] = y + 168 + 22
    section(st['y'], 'TA SEMAINE'); st['y'] += 36
    table([0.16, 0.24, 0.45, 0.15], ['Jour', 'Séance', 'Contenu', 'Durée'], [
        ['Lundi', 'A · Force', 'Soulevé de terre lourd, rowing un bras sur banc, tirage élastique au nombril', '45 min environ'],
        ['Mercredi', 'Course zone 2', 'Endurance de base, sans te mettre dans le rouge', '35 à 45 min'],
        ['Vendredi', 'B · Résistance et HIIT', 'Soulevé de terre léger, HIIT box et swing', '35 min environ']], size=10)
    p("La séance A suit un jour de repos complet. Tu peux décaler les jours, à condition de garder au moins un jour entre A et B.", size=10, color=OLIVE)
    bw2 = (CW - 10) / 2
    he = bullets(0, 0, bw2 - 32, [b(x) for x in PG['echauffement']], size=9.5, draw=False)
    hc = bullets(0, 0, bw2 - 32, [b(x) for x in PG['calme']], size=9.5, draw=False)
    hh = max(he, hc) + 46
    need(hh + 10)
    rrect(MX, st['y'], bw2, hh, 12, WHITE, SAND); rrect(MX + bw2 + 10, st['y'], bw2, hh, 12, WHITE, SAND)
    text(MX + 16, st['y'] + 12, 'ÉCHAUFFEMENT · 12 MIN', 'BS', 15, INK)
    text(MX + bw2 + 26, st['y'] + 12, 'RETOUR AU CALME · 5 MIN', 'BS', 15, INK)
    bullets(MX + 16, st['y'] + 36, bw2 - 32, [b(x) for x in PG['echauffement']], size=9.5)
    bullets(MX + bw2 + 26, st['y'] + 36, bw2 - 32, [b(x) for x in PG['calme']], size=9.5)
    st['y'] += hh + 10
    p("Échauffement et retour au calme à chaque séance A et B. Pour la course, la mise en route et le retour au calme sont dans la séance elle-même.", size=10, color=OLIVE)

    # ---------------------------------------------------------- 5 · les exercices
    used = ['sdt', 'rowBanc', 'tirageNombril', 'box', 'swing']
    new_page('LES EXERCICES', 'TES EXERCICES', '5 mouvements, à lire une fois')
    tags = {'sdt': 'CHAÎNE POSTÉRIEURE', 'rowBanc': 'DOS', 'tirageNombril': 'DOS, ÉPAULES', 'box': 'JAMBES, SOUFFLE', 'swing': 'HANCHES, SOUFFLE'}
    for i, k in enumerate(used):
        e = EX[k]
        tx = MX + 60; w = RIGHT - tx - 16
        items = [b(x) for x in e['c']]
        hb = bullets(tx, 0, w, items, size=10, draw=False)
        hr = para(0, 0, w, '<b>Repère :</b> ' + b(e['r']), size=10, leading=14, draw=False)
        h = 14 + 22 + hb + 5 + hr + 12
        need(h + 8, 'LES EXERCICES', 'TES EXERCICES', 'Suite')
        y = st['y']
        rrect(MX, y, CW, h, 12, WHITE, SAND)
        rrect(MX + 14, y + 14, 30, 30, 7, INK)
        text(MX + 29, y + 17, str(i + 1), 'BS', 19, YEL, 'c')
        text(tx, y + 13, b(e['n']).upper(), 'BS', 16, INK)
        text(RIGHT - 16, y + 17, tags[k], 'Carlito-Bold', 8.5, OLIVE, 'r', cs=1.5)
        bullets(tx, y + 36, w, items, size=10)
        para(tx, y + 36 + hb + 5, w, '<b>Repère :</b> ' + b(e['r']), size=10, leading=14, color=OLIVE)
        st['y'] += h + 8

    # ---------------------------------------------------------- 6 · tirage élastique et HIIT
    need(330, 'TIRAGE ET HIIT')
    st['y'] += 8
    section(st['y'], 'LE TIRAGE ÉLASTIQUE', 'Tempos et bandes'); st['y'] += 36
    p("Le tirage élastique complète le soulevé de terre et le rowing. <b>La phase de retour est la plus importante</b> : l'élastique ne te ramène pas, c'est toi qui le laisses revenir lentement. Une seule fois par semaine, en séance A : 3 séries de 8.")
    table([0.2, 0.5, 0.3], ['Tempo', 'Ce que ça veut dire', 'Quand'], [
        ['1-1-3', '1 s de traction, 1 s de pause bras pliés, 3 s de retour contrôlé', 'Bloc 1 · le tempo de référence'],
        ['1-0-4', '1 s de traction, retour lent de 4 s, toujours sous tension', 'Bloc 2'],
        ['1-1-3 et 1-0-4', 'Une série sur deux avec chaque tempo', 'Bloc 3']], size=10)
    p("<b>Les bandes (couleurs Decathlon)</b> : commence par la plus légère pour apprendre le geste. Tu passes à la suivante quand tes 3 séries de 8 sont propres au tempo du bloc. La résistance de chaque couleur est indiquée sur la fiche produit : vérifie-la avant l'achat.")
    st['y'] += 6
    need(260, 'TIRAGE ET HIIT', 'LE HIIT BOX ET SWING', 'Séance B')
    if st['y'] > 140:
        section(st['y'], 'LE HIIT BOX ET SWING', 'Séance B'); st['y'] += 36
    stat_cards(st['y'], [('1 TOUR', '= 1 effort'), ('40 S', "d'effort, 20 s de repos"), ('10 À 12', 'tours'), ('10 À 12', 'minutes')], dark=True)
    st['y'] += 74
    p("<b>Un tour, c'est un effort : 40 s de travail, puis 20 s de repos.</b> Les tours alternent box et swing. Tu pars de tes 8 tours actuels : 10 tours au bloc 1, 12 au bloc 2, puis 12 tours en 45 s d'effort et 15 s de repos au bloc 3 ; 8 tours les semaines allégées. Si 12 tours deviennent faciles, on monte la kettlebell plutôt que d'ajouter des tours. La séance guidée enchaîne les tours et bipe à chaque changement.")
    st['y'] += bullets(MX, st['y'], CW, [
        "<b>Box</b> de 30 à 40 cm : pied entier posé, on redescend sans sauter, on alterne la jambe qui monte.",
        "<b>Swing à la russe</b> : la kettlebell monte à hauteur de poitrine, pas au-dessus de la tête. Ce sont les hanches qui propulsent.",
        "<b>Kettlebell</b> : garde ton poids actuel au bloc 1 ; la séance guidée le note pour suivre tes progrès. Si le dos s'arrondit en bas du swing, pose-la."], size=10.5) + 10

    # ---------------------------------------------------------- 7 · les trois blocs
    def bloc_page(Wk, ph, a, z, intro):
        A = Wk['seances'][0]; B = Wk['seances'][2]
        if st['label'] == 'LES BLOCS' and st['y'] + 400 <= LIMIT:
            st['y'] += 14; section(st['y'], '%s · SEMAINES %d À %d' % (ph, a, z), 'Réserve : 1 à 2 répétitions'); st['y'] += 36
        else:
            new_page('LES BLOCS', '%s · SEMAINES %d À %d' % (ph, a, z), 'Réserve : 1 à 2 répétitions')
        p(intro)
        need(100)
        text(MX, st['y'], 'SÉANCE A · FORCE', 'BS', 15, INK); st['y'] += 24
        rows = []
        for x in A['items']:
            sr = '%d × %d%s' % (x['s'], x['r'][0] if x['r'][0] == x['r'][1] else 0, '') if x['r'][0] == x['r'][1] else '%d × %d à %d' % (x['s'], x['r'][0], x['r'][1])
            if x.get('par'):
                sr += ' par ' + x['par']
            ch = ('%d à %d %% du max' % tuple(x['pct'])) if x.get('pct') else b(x['m']) if x['e'] == 'tirageNombril' else 'Haltère : double progression'
            if x.get('tempo'):
                ch += ', tempo ' + b(x['tempo'])
            rows.append([b(EX[x['e']]['n']), sr, ch, dur(x['rep'])])
        table([0.3, 0.2, 0.36, 0.14], ['Exercice', 'Séries × rép.', 'Charge', 'Repos'], rows, size=10)
        need(100)
        text(MX, st['y'], 'COURSE · ZONE 2', 'BS', 15, INK); st['y'] += 22
        p('35 à 45 minutes à allure de conversation : 5 minutes de mise en route, la course, puis 5 minutes de marche et d\'étirements.', size=10)
        need(100)
        text(MX, st['y'], 'SÉANCE B · RÉSISTANCE ET HIIT', 'BS', 15, INK); st['y'] += 24
        x, hx = B['items'][0], B['items'][1]
        table([0.3, 0.2, 0.36, 0.14], ['Exercice', 'Séries × rép.', 'Charge', 'Repos'], [
            [b(EX[x['e']]['n']), '%d × %d' % (x['s'], x['r'][0]), '%d à %d %% du max, tempo %s' % (x['pct'][0], x['pct'][1], x['tempo']), dur(x['rep'])],
            ['HIIT box et swing', '%d tours (%d box, %d swing)' % (hx['hiit']['tours'], hx['hiit']['tours'] // 2, hx['hiit']['tours'] // 2), '%d s effort, %d s repos, en alternance' % (hx['hiit']['on'], hx['hiit']['off']), '—']], size=10)

    bloc_page(W1, 'FONDATION', 1, 4, "Apprendre le geste et installer les charges : 4 × 5 au soulevé de terre, entre 65 et 75 % de ton max. <b>Semaine 4 allégée</b> : mêmes charges, une série de moins (3 × 5, rowing et tirage 2 séries, soulevé léger 2 × 12, HIIT 8 tours), puis l'audit.")
    bloc_page(W5, 'CHARGE', 5, 8, "Plus lourd, moins de répétitions : 4 × 4 entre 75 et 85 %. Le tirage passe au tempo 1-0-4. <b>Semaine 8 allégée</b> puis audit, comme en semaine 4.")
    bloc_page(W9, 'CONSOLIDATION', 9, 12, "Les charges les plus lourdes du programme : 4 × 3 entre 80 et 88 %. Le tirage alterne les deux tempos, avec la bande la plus forte. <b>Semaine 12</b> : la course, puis l'audit final.")

    # ---------------------------------------------------------- 8 · carnet papier
    new_page('TON CARNET', 'TON CARNET', 'Si tu préfères le papier')
    p("La séance guidée note tout pour toi. Si tu préfères le papier, inscris ici la charge de ta meilleure série de chaque séance, en kilos. Pour le tirage, la couleur de la bande ; pour le HIIT, les tours et le poids de la kettlebell.", size=10, color=OLIVE)
    rows = []
    for w in plan[:11]:
        lab = 'S%d' % w['w'] + (' · allégée' if w['w'] % 4 == 0 else '')
        rows.append([lab, '', '', '', '', ''])
    table([0.16, 0.17, 0.17, 0.17, 0.17, 0.16], ['Semaine', 'Soulevé lourd', 'Rowing', 'Tirage', 'Soulevé léger', 'HIIT'], rows, size=10.5, zebra=False)

    # ---------------------------------------------------------- 9 · reprise et bilan
    need(220)
    section(st['y'], "TU T'ES ARRÊTÉE EN ROUTE ?"); st['y'] += 36
    p("Ce n'est pas un échec, c'est la vie. La force se garde bien deux à trois semaines, baisse ensuite, et se reprend plus vite qu'elle ne s'est construite : <b>tu as perdu un peu, tu ne repars pas de zéro.</b> La séance guidée lit ton carnet et te dit où reprendre.")
    lab = ["Jusqu'à 2 semaines", '3 à 6 semaines', '7 à 12 semaines', 'Plus de 3 mois']
    table([0.28, 0.72], ['Durée de la pause', 'Où reprendre'], [[l, b(r[2])] for l, r in zip(lab, PG['reprise'])], size=10)
    p("Une blessure ou une douleur : avis médical d'abord, puis la ligne du dessous.", size=10, color=OLIVE)

    # ---------------------------------------------------------- 10 · sécurité et suite
    new_page('SÉCURITÉ ET SUITE', 'TA SÉCURITÉ')
    safe = ["<b>Le dos</b> : une douleur lombaire aiguë arrête la séance. Une gêne qui ne bouge pas ou diminue pendant la séance, tu continues ; une douleur pendant l'effort ou plus forte le lendemain, tu arrêtes l'exercice et tu m'écris.",
            "<b>Le geste avant la charge</b> : fais vérifier ton soulevé de terre et ton swing avant les premières séances lourdes.",
            "<b>Respiration</b> : inspire et gaine avant de soulever, souffle en fin de montée ; ne bloque pas ta respiration plusieurs répétitions de suite.",
            "<b>Avis médical</b> avant de commencer en cas de problème cardiaque ou de tension, de douleur de dos qui dure, d'opération récente ou de grossesse."]
    st['y'] += bullets(MX, st['y'], CW, safe, size=10.5) + 18
    p("Ce programme donne des repères généraux. Il ne remplace pas l'avis d'un médecin. Réservé à ton usage personnel.", size=9.5, leading=13.5, color=OLIVE, gap=20)
    need(160)
    section(st['y'], 'TON BILAN DE FIN'); st['y'] += 36
    p("Pas un jugement : les marches franchies. La séance guidée le remplit pour toi.", size=10.5, color=OLIVE)
    table([0.5, 0.5], ['Repère', 'Toi'], [['Soulevé de terre : départ, puis semaine 12', ''], ['Séances faites', ''], ['Pauses, et reprises', '']], size=10.5, zebra=False)
    need(150)
    rrect(MX, st['y'], CW, 140, 14, INK)
    text(MX + 18, st['y'] + 18, 'ET APRÈS ?', 'BS', 22, YEL)
    para(MX + 18, st['y'] + 52, CW - 36, b(PG['suite']) + " Garde tes trois créneaux : c'est la régularité qui fait la différence.", size=11, leading=16, color=CREAM)
    para(MX + 18, st['y'] + 104, CW - 36, "Une question : <b>contact@alphasince.fr</b> · alphasince.fr", size=10.5, leading=15, color=SAND)
    st['y'] += 150
    footer(st['n']); c.showPage()
    return st['n']


n = build('/dev/null', 99)
n2 = build(OUTFILE, n)
assert n == n2, (n, n2)
print('ok', OUTFILE, n, 'pages')
