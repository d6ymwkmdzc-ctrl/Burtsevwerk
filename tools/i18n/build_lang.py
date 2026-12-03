"""Build /cs/ and /de/ from the Slovak index.html.  usage: python3 build_lang.py cs|de"""
import json, re, sys, os, html as H

LANG = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'index.html')
OUT = os.path.join(ROOT, LANG, 'index.html')

CFG = {
 'cs': dict(
    pairs=os.path.join(HERE, 'cs_pairs.json'), html_lang='cs', hreflang='cs',
    fix={
      24: 'Spuštění, firemní profil na Googlu, Search Console, měření poptávek v Google Analytics a správa webu, aby přinášel poptávky i za rok.',
      59: 'Výrobní firma potřebuje katalog strojů, parametry, certifikáty a B2B poptávky. To se nedá poskládat z hotové šablony.',
      74: 'SEO je v ceně: rychlost, popisy stránek, strukturovaná data, firemní profil na Googlu a Search Console. Web připravíme i pro AI vyhledávání.',
      86: 'Společně vybereme název podle vaší firmy a konkurence. Doménu zaregistrujeme na vaše jméno — web i doména jsou vaše. Pokud už doménu máte, jednoduše ji napojíme na nový web.',
      91: 'Nezávazná konzultace je zdarma — nový web, redesign, webová aplikace či AI chatbot pro firmu. Ozveme se obvykle do 24 hodin.',
      61: 'Strukturovaná data, popisy, rychlost a obsah připravený pro Google i pro odpovědi ChatGPT. SEO je v ceně, ne příplatek.',
      62: 'Čtěte (slovensky): Kolik stojí web v roce 2026 →',
      9: 'Pracujeme online',
    },
    title='Tvorba webových stránek od 290 € | BurtsevWerk',
    ogdesc='Weby na míru bez šablon, SEO v ceně a AI analýza webu zdarma. Pracujeme online pro celou ČR.',
    area='["Česko", "Slovensko"]', langs='["cs", "sk", "en", "ru", "uk"]',
    ld=[('"Tvorba webových stránok na mieru, AI riešenia a správa webu pre firmy a živnostníkov."', '"Tvorba webových stránek na míru, AI řešení a správa webu pro firmy a živnostníky."'),
        ('"name": "Cenník"', '"name": "Ceník"'), ('"Webová stránka na mieru"', '"Webová stránka na míru"'),
        ('"Sprevádzanie a správa webu"', '"Správa webu"'), ('"unitText": "mesiac"', '"unitText": "měsíc"'),
        ('"Reklama na sociálnych sieťach (Instagram, Facebook — Meta Ads)"', '"Reklama na sociálních sítích (Instagram, Facebook — Meta Ads)"'),
        ('"Nastavenie kampaní, cielenie na región a meranie dopytov. Cena dohodou."', '"Nastavení kampaní, cílení na region a měření poptávek. Cena dohodou."')],
    extra=[
      ('placeholder="www.vasafirma.sk"', 'placeholder="www.vasefirma.cz"'),
      ('aria-label="Let ponad oblaky k obrovskému stromu na skale a okolo neho"', 'aria-label="Let nad oblaky k obrovskému stromu na skále a kolem něj"'),
      ('alt="Ukážka webu pre ambulanciu na počítači a v mobile: AI asistent, cvičenia, knihy autora"', 'alt="Ukázka webu pro ordinaci na počítači a v mobilu: AI asistent, cvičení, knihy autora"'),
      ('aria-label="Otvoriť menu"', 'aria-label="Otevřít menu"'), ('aria-label="Zavrieť menu"', 'aria-label="Zavřít menu"'),
      ('aria-label="Hlavné menu"', 'aria-label="Hlavní menu"'),
      ("o?'Zavrieť':'Kontaktujte nás'", "o?'Zavřít':'Kontaktujte nás'"),
      ('Nastala chyba. Skúste to znova.', 'Nastala chyba. Zkuste to znovu.'),
      ('Server neodpovedá. Skúste to o chvíľu.', 'Server neodpovídá. Zkuste to za chvíli.'),
      ('Spojenie so serverom zlyhalo. Skúste to o chvíľu.', 'Spojení se serverem selhalo. Zkuste to za chvíli.'),
      ('Načítavam web…', 'Načítám web…'), ('Meriam rýchlosť na mobile…', 'Měřím rychlost na mobilu…'),
      ('Kontrolujem Google a AI vyhľadávanie…', 'Kontroluji Google a AI vyhledávání…'),
      ('AI pripravuje odporúčania…', 'AI připravuje doporučení…'),
      ('Server sa prebúdza, ešte chvíľu strpenie…', 'Server se probouzí, ještě chvilku strpení…'),
      ("'Rýchlosť na mobile: '", "'Rychlost na mobilu: '"), ("'Načítanie: '", "'Načtení: '"),
      ("'Mobilná verzia ✓':'Mobilná verzia ✕'", "'Mobilní verze ✓':'Mobilní verze ✕'"),
      ('"3 rady na začiatok"', '"3 rady na začátek"'), ("'Chcem to vylepšiť →'", "'Chci to vylepšit →'"), ("'100. Chcem vedieť, čo s tým urobiť.'", "'100. Chci vědět, co s tím dělat.'"),
      ('Výsledok pripravila AI z verejne dostupných údajov webu. Je orientačný.', 'Výsledek připravila AI z veřejně dostupných údajů webu. Je orientační.'),
      ('Zadajte e-mail alebo telefón, aby sme vám mohli odpovedať.', 'Zadejte e-mail nebo telefon, abychom vám mohli odpovědět.'),
      ('Ďakujeme! Správa prišla, ozveme sa čo najskôr.', 'Děkujeme! Zpráva dorazila, ozveme se co nejdříve.'),
      ("' Alebo napíšte priamo na '", "' Nebo napište přímo na '"),
      ('aria-label="Ukážka 3D showroomu: prechádzka výstavným stánkom so strojmi, cenami a AI asistentom"', 'aria-label="Ukázka 3D showroomu: procházka výstavním stánkem se stroji, cenami a AI asistentem"'),
      ('Web vám dnes urobí aj školák. <span style="color: var(--acc)">My nerobíme web — robíme vašu myšlienku.</span>', 'Web vám dnes udělá i školák. <span style="color: var(--acc)">My neděláme web — děláme vaši myšlenku.</span>'),
      ('● Digitálne riešenia bez hraníc <span class="blink">_</span>', '● Digitální řešení bez hranic <span class="blink">_</span>'),
      ('<span>Weby, ktoré vystúpia z radu</span>', '<span>Weby, které vyčnívají z řady</span>'),
      ('letter-spacing: 0">/ mesiac</span>', 'letter-spacing: 0">/ měsíc</span>'),
    ],
    footer='Slovenská verze webu',
 ),
 'de': dict(
    pairs=os.path.join(HERE, 'de_pairs.json'), html_lang='de-AT', hreflang='de-AT', fix={},
    title='Homepage erstellen lassen ab 290 € | BurtsevWerk',
    ogdesc='Maßgeschneiderte Websites ohne Templates, SEO inklusive, kostenlose KI-Webanalyse. Online für ganz Österreich.',
    area='["Österreich", "Slowakei"]', langs='["de", "en", "sk", "cs", "ru", "uk"]',
    ld=[('"Tvorba webových stránok na mieru, AI riešenia a správa webu pre firmy a živnostníkov."', '"Maßgeschneiderte Websites, KI-Lösungen und Website-Betreuung für Unternehmen und Selbstständige."'),
        ('"name": "Cenník"', '"name": "Preise"'), ('"Webová stránka na mieru"', '"Maßgeschneiderte Website"'),
        ('"Firemný web s katalógom"', '"Firmenwebsite mit Katalog"'),
        ('"Sprevádzanie a správa webu"', '"Website-Betreuung"'), ('"unitText": "mesiac"', '"unitText": "Monat"'),
        ('"Reklama na sociálnych sieťach (Instagram, Facebook — Meta Ads)"', '"Social-Media-Werbung (Instagram, Facebook — Meta Ads)"'),
        ('"Nastavenie kampaní, cielenie na región a meranie dopytov. Cena dohodou."', '"Kampagnen-Setup, regionales Targeting und Messung der Anfragen. Preis auf Anfrage."')],
    extra=[
      ('placeholder="www.vasafirma.sk"', 'placeholder="www.ihrefirma.at"'),
      ('aria-label="Let ponad oblaky k obrovskému stromu na skale a okolo neho"', 'aria-label="Flug über den Wolken zu einem riesigen Baum auf einem Felsen"'),
      ('alt="Ukážka webu pre ambulanciu na počítači a v mobile: AI asistent, cvičenia, knihy autora"', 'alt="Beispiel-Website für eine Ordination am Computer und am Handy: KI-Assistent, Übungen, Bücher des Autors"'),
      ('aria-label="Jazyk"', 'aria-label="Sprache"'),
      ('aria-label="Otvoriť menu"', 'aria-label="Menü öffnen"'), ('aria-label="Zavrieť menu"', 'aria-label="Menü schließen"'),
      ('aria-label="Hlavné menu"', 'aria-label="Hauptmenü"'), ('aria-label="Kontaktujte nás"', 'aria-label="Kontakt"'),
      ("o?'Zavrieť':'Kontaktujte nás'", "o?'Schließen':'Kontakt'"),
      ('Nastala chyba. Skúste to znova.', 'Ein Fehler ist aufgetreten. Bitte versuchen Sie es erneut.'),
      ('Server neodpovedá. Skúste to o chvíľu.', 'Der Server antwortet nicht. Bitte versuchen Sie es gleich noch einmal.'),
      ('Spojenie so serverom zlyhalo. Skúste to o chvíľu.', 'Verbindung zum Server fehlgeschlagen. Bitte versuchen Sie es gleich noch einmal.'),
      ('Načítavam web…', 'Website wird geladen…'), ('Meriam rýchlosť na mobile…', 'Mobile Geschwindigkeit wird gemessen…'),
      ('Kontrolujem Google a AI vyhľadávanie…', 'Google und KI-Suche werden geprüft…'),
      ('AI pripravuje odporúčania…', 'KI erstellt Empfehlungen…'),
      ('Server sa prebúdza, ešte chvíľu strpenie…', 'Der Server startet, einen Moment Geduld…'),
      ("'Rýchlosť na mobile: '", "'Mobile Geschwindigkeit: '"), ("'Načítanie: '", "'Ladezeit: '"),
      ("'Bez HTTPS ✕'", "'Kein HTTPS ✕'"),
      ("'Mobilná verzia ✓':'Mobilná verzia ✕'", "'Mobile Version ✓':'Mobile Version ✕'"),
      ('"3 rady na začiatok"', '"3 Tipps für den Start"'), ("'Chcem to vylepšiť →'", "'Das möchte ich verbessern →'"), ("'100. Chcem vedieť, čo s tým urobiť.'", "'100. Ich möchte wissen, was ich tun kann.'"),
      ('Výsledok pripravila AI z verejne dostupných údajov webu. Je orientačný.', 'Das Ergebnis wurde von KI aus öffentlich zugänglichen Daten der Website erstellt und ist ein Richtwert.'),
      ('Zadajte e-mail alebo telefón, aby sme vám mohli odpovedať.', 'Bitte geben Sie E-Mail oder Telefon an, damit wir antworten können.'),
      ('Ďakujeme! Správa prišla, ozveme sa čo najskôr.', 'Danke! Ihre Nachricht ist angekommen, wir melden uns so bald wie möglich.'),
      ("' Alebo napíšte priamo na '", "' Oder schreiben Sie direkt an '"),
      ('aria-label="Ukážka 3D showroomu: prechádzka výstavným stánkom so strojmi, cenami a AI asistentom"', 'aria-label="Beispiel 3D-Showroom: Rundgang durch einen Messestand mit Maschinen, Preisen und KI-Assistent"'),
      ('Web vám dnes urobí aj školák. <span style="color: var(--acc)">My nerobíme web — robíme vašu myšlienku.</span>', 'Eine Website baut Ihnen heute sogar ein Schüler. <span style="color: var(--acc)">Wir bauen keine Website – wir bauen Ihre Idee.</span>'),
      ('● Digitálne riešenia bez hraníc <span class="blink">_</span>', '● Digitale Lösungen ohne Grenzen <span class="blink">_</span>'),
      ('<span>Weby, ktoré vystúpia z radu</span>', '<span>Websites, die herausstechen</span>'),
      ('letter-spacing: 0">/ mesiac</span>', 'letter-spacing: 0">/ Monat</span>'),
    ],
    footer='Slowakische Version',
 ),
 'en': dict(
    pairs=os.path.join(HERE, 'en_pairs.json'), html_lang='en', hreflang='en', fix={},
    title='Web Design in Slovakia from 290 € | BurtsevWerk',
    ogdesc='Custom websites without templates, SEO included, free AI website check. Based in Banská Bystrica, working online across Slovakia.',
    area='["Slovakia"]', langs='["en", "sk", "cs", "de", "ru", "uk"]',
    ld=[('"Tvorba webových stránok na mieru, AI riešenia a správa webu pre firmy a živnostníkov."', '"Custom websites, AI solutions and website care for companies and small business owners."'),
        ('"name": "Cenník"', '"name": "Prices"'), ('"Webová stránka na mieru"', '"Custom website"'),
        ('"Firemný web s katalógom"', '"Business website with a catalogue"'),
        ('"Sprevádzanie a správa webu"', '"Website care"'), ('"unitText": "mesiac"', '"unitText": "month"'),
        ('"Reklama na sociálnych sieťach (Instagram, Facebook — Meta Ads)"', '"Social media ads (Instagram, Facebook — Meta Ads)"'),
        ('"Nastavenie kampaní, cielenie na región a meranie dopytov. Cena dohodou."', '"Campaign setup, regional targeting and enquiry tracking. Price on request."'),
        ('"AI analýza webu"', '"AI website check"')],
    extra=[
      ('placeholder="www.vasafirma.sk"', 'placeholder="www.yourcompany.com"'),
      ('aria-label="Let ponad oblaky k obrovskému stromu na skale a okolo neho"', 'aria-label="Flight above the clouds to a giant tree on a rock"'),
      ('alt="Ukážka webu pre ambulanciu na počítači a v mobile: AI asistent, cvičenia, knihy autora"', 'alt="Example website for a private clinic on computer and phone: AI assistant, exercises, the author\'s books"'),
      ('aria-label="Jazyk"', 'aria-label="Language"'),
      ('aria-label="Otvoriť menu"', 'aria-label="Open menu"'), ('aria-label="Zavrieť menu"', 'aria-label="Close menu"'),
      ('aria-label="Hlavné menu"', 'aria-label="Main menu"'), ('aria-label="Kontaktujte nás"', 'aria-label="Contact us"'),
      ("o?'Zavrieť':'Kontaktujte nás'", "o?'Close':'Contact us'"),
      ('Nastala chyba. Skúste to znova.', 'Something went wrong. Please try again.'),
      ('Server neodpovedá. Skúste to o chvíľu.', 'The server is not responding. Please try again in a moment.'),
      ('Spojenie so serverom zlyhalo. Skúste to o chvíľu.', 'Could not connect to the server. Please try again in a moment.'),
      ('Načítavam web…', 'Loading the website…'), ('Meriam rýchlosť na mobile…', 'Measuring mobile speed…'),
      ('Kontrolujem Google a AI vyhľadávanie…', 'Checking Google and AI search…'),
      ('AI pripravuje odporúčania…', 'AI is preparing tips…'),
      ('Server sa prebúdza, ešte chvíľu strpenie…', 'The server is waking up, one moment please…'),
      ("'Rýchlosť na mobile: '", "'Mobile speed: '"), ("'Načítanie: '", "'Load time: '"),
      ("'Bez HTTPS ✕'", "'No HTTPS ✕'"),
      ("'Mobilná verzia ✓':'Mobilná verzia ✕'", "'Mobile version ✓':'Mobile version ✕'"),
      ('"3 rady na začiatok"', '"3 tips to start with"'), ("'Chcem to vylepšiť →'", "'I want to improve it →'"), ("'100. Chcem vedieť, čo s tým urobiť.'", "'100. I want to know what to do about it.'"),
      ('Výsledok pripravila AI z verejne dostupných údajov webu. Je orientačný.', 'This result was prepared by AI from publicly available data of the website. It is a guide only.'),
      ('Zadajte e-mail alebo telefón, aby sme vám mohli odpovedať.', 'Please enter an email or phone number so we can reply.'),
      ('Ďakujeme! Správa prišla, ozveme sa čo najskôr.', 'Thank you! Your message has arrived, we will reply as soon as possible.'),
      ("' Alebo napíšte priamo na '", "' Or write directly to '"),
      ('aria-label="Ukážka 3D showroomu: prechádzka výstavným stánkom so strojmi, cenami a AI asistentom"', 'aria-label="3D showroom example: a walk through a trade fair stand with machines, prices and an AI assistant"'),
      ('Web vám dnes urobí aj školák. <span style="color: var(--acc)">My nerobíme web — robíme vašu myšlienku.</span>', 'Today, even a schoolkid can build you a website. <span style="color: var(--acc)">We don\'t build websites — we build your idea.</span>'),
      ('● Digitálne riešenia bez hraníc <span class="blink">_</span>', '● Digital solutions without borders <span class="blink">_</span>'),
      ('<span>Weby, ktoré vystúpia z radu</span>', '<span>Websites that stand out</span>'),
      ('letter-spacing: 0">/ mesiac</span>', 'letter-spacing: 0">/ month</span>'),
    ],
    footer='Slovak version',
 ),
}[LANG]

P = {int(k): v for k, v in json.load(open(CFG['pairs'])).items()}
for k, v in CFG['fix'].items():
    P[k] = (P[k][0], v)
DESC = P[2][1]
URL = f'https://www.burtsevwerk.eu/{LANG}/'

s = open(SRC, encoding='utf-8').read()
miss = []

def rep(old, new, must=True):
    global s
    if old not in s:
        if must: raise SystemExit('NOT FOUND: ' + old[:90])
        miss.append('REP:' + old[:60]); return
    s = s.replace(old, new)

# ---- head ----
rep('<html lang="sk">', f'<html lang="{CFG["html_lang"]}">')
rep('<title>Tvorba web stránok Banská Bystrica od 290 € | BurtsevWerk</title>', f'<title>{CFG["title"]}</title>')
rep(P[2][0].replace('META DESCRIPTION: ', ''), DESC)
rep('<link rel="canonical" href="https://www.burtsevwerk.eu/">', f'<link rel="canonical" href="{URL}">')
rep('<meta property="og:url" content="https://www.burtsevwerk.eu/">', f'<meta property="og:url" content="{URL}">')
rep('<meta property="og:title" content="Tvorba web stránok Banská Bystrica od 290 € | BurtsevWerk">', f'<meta property="og:title" content="{CFG["title"]}">')
rep('Weby na mieru bez šablón, SEO v cene a AI analýza webu zadarmo. Banská Bystrica a celé Slovensko.', CFG['ogdesc'])

# ---- assets live at root ----
for f in ['tree.webp', 'tree_v.webp', 'depth.png', 'depth_v.png', 'showroom-3d.mp4', 'showroom-3d.webp',
          'ukazka-ambulancia.webp', 'ukazka-ambulancia-sm.webp', 'matronyan-demo.mp4', 'matronyan-demo.webp']:
    s = re.sub(r'(["\'(\s,])' + re.escape(f), lambda m: m.group(1) + '/' + f, s)
s = s.replace('//tree', '/tree').replace('www.burtsevwerk.eu//', 'www.burtsevwerk.eu/')

# ---- JSON-LD ----
rep('"url": "https://www.burtsevwerk.eu/"', f'"url": "{URL}"', must=False)
rep('"areaServed": ["Banská Bystrica", "Zvolen", "Brezno", "Banskobystrický kraj", "Slovensko"]', f'"areaServed": {CFG["area"]}', must=False)
rep('"knowsLanguage": ["sk", "pl", "en", "ru", "uk"]', f'"knowsLanguage": {CFG["langs"]}', must=False)
for a, b in CFG['ld']:
    rep(a, b, must=False)

# ---- hidden labels / JS / mixed markup first (longer contexts) ----
for a, b in CFG['extra']:
    if a in s: s = s.replace(a, b)
    else: miss.append('EXTRA:' + a[:70])

# ---- visible texts, longest first ----
pairs = sorted((P[i] for i in P if i >= 3), key=lambda p: -len(p[0]))
for src, dst in pairs:
    if src == dst: continue
    if src in s: s = s.replace(src, dst)
    elif H.escape(src, quote=False) in s: s = s.replace(H.escape(src, quote=False), H.escape(dst, quote=False))
    else: miss.append(src[:70])

# hero line with links (Slovak SEO line) -> short line
s = re.sub(r'>Tvorba web stránok na mieru · Banská Bystrica · <a [^>]*>Zvolen</a> · <a [^>]*>Brezno</a> · celé Slovensko</p>',
           '>' + P[9][1] + '</p>', s)

# analyzer language
rep("post('/api/analyze',{url:url,hp:", f"post('/api/analyze',{{lang:'{LANG}',url:url,hp:")

# language pills: mark current
def pills(cur):
    items = [('sk', '/', 'sk', 'SK'), ('cs', '/cs/', 'cs', 'CZ'), ('de', '/de/', 'de-AT', 'DE'), ('en', '/en/', 'en', 'EN')]
    return '\n'.join(f'<a class="pill on" href="{h}" hreflang="{hl}" aria-current="page">{t}</a>' if k == cur
                     else f'<a class="pill" href="{h}" hreflang="{hl}" lang="{k}">{t}</a>' for k, h, hl, t in items)
s, n = re.subn(r'<a class="pill on" href="/" hreflang="sk" aria-current="page">SK</a>\n<a class="pill" href="/cs/"[^\n]*\n<a class="pill" href="/de/"[^\n]*\n<a class="pill" href="/en/"[^\n]*', pills(LANG), s)
assert n == 1, 'pills'

# footer: Slovak city list -> link to Slovak version
s, n = re.subn(r'<span style="text-transform: none">Tvorba web stránok: .*?</span>\n',
               f'<span style="text-transform: none"><a href="/" hreflang="sk" style="color: inherit">{CFG["footer"]}</a></span>\n', s, count=1, flags=re.S)
assert n == 1, 'footer'

s = s.replace('href="blog/', 'href="/blog/').replace('href="tvorba-web-stranok-', 'href="/tvorba-web-stranok-')

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(s)
print(LANG, 'missing:', miss)
