# SEO-Plan Yunamii — Stand 6. Dez 2026

Ziel: yunamii.com und die Produkte (Cubamii, Lingua, Katsumii) in klassischer Google-Suche **und** in Googles AI-Funktionen (AI Overviews, AI Mode) so gut auffindbar machen wie möglich.

Dieser Plan beruht auf dem Code der Site (`site/`), einer Prüfung der Live-Seite und Googles Doku zu AI-Funktionen. **Nicht verifiziert** (siehe Abschnitt 8): Indexierungsstatus, Core Web Vitals, Search-Console-Daten. Keine Rankinggarantien: Domain und Produkte sind neu, die Wirkung kommt in Wochen bis Monaten.

---

## 1. Was Google über AI-Suche sagt (Primärquelle)

Quelle: [AI features and your website](https://developers.google.com/search/docs/appearance/ai-features) und die verlinkte Seite zu den Generative-AI-Controls.

- AI Overviews und AI Mode nutzen die **normalen Ranking- und Qualitätssysteme**. Es gibt kein separates „AI-SEO". Wer klassisch gut ist, ist auch dort gut aufgestellt.
- Voraussetzung: Seite **indexiert** und **snippet-fähig** (kein `nosnippet`).
- Empfohlen: eigenständiger, nützlicher, korrekter, aktueller Inhalt; klare Überschriften; passende Bilder/Videos; gutes Crawling, Seitenerlebnis, JavaScript-SEO-Grundlagen, wenig Duplikate.
- **Nicht nötig**: `llms.txt`, spezielle AI-Dateien oder -Markup, Inhalt in Mini-Häppchen zerlegen, „für AI schreiben". → Wir bauen das nicht.
- Structured Data ist **nicht erforderlich**, aber weiter sinnvoll (Rich Results, Entitätsverständnis). Es muss zum sichtbaren Text passen.
- Reporting: Search Console hat einen Bericht zu AI-Funktionen (Klicks/Impressionen aus AI Overviews/AI Mode).

**Konsequenz:** Der Hebel ist (1) saubere Technik, (2) klare, zitierfähige Inhalte pro Produkt, (3) Entität/Marke und Backlinks, (4) Messung. Genau darauf ist der Plan aufgebaut.

---

## 2. Ist-Stand

### Bereits gut
- Statisches HTML, sauberes Rendering ohne Build-Schritt; Inhalt steht im HTML (nicht erst per JS erzeugt).
- Pro Seite: `<title>`, Description, Canonical, Open Graph, Twitter-Card, 1× `<h1>`, alle 101 geprüften Bilder mit `alt`.
- JSON-LD: Organization + WebSite (Start), MobileApplication (Cubamii).
- `robots.txt` offen + Sitemap; 404 mit `noindex`; `www` und `http` leiten per 301 auf `https://yunamii.com/`.
- Eigene Social-Bilder (1200×630) für Start und Cubamii.

### Lücken und Risiken (nach Gewicht)
| # | Befund | Wirkung |
|---|---|---|
| 1 | Keine Belege, dass die Seite indexiert ist. Eine `site:yunamii.com`-Suche (nur ein US-Suchtool, nicht aussagekräftig) lieferte nichts; „Cubamii 3D nonogram Android" fand weder Site noch Play-Eintrag. Search-Console-Einrichtung steht in der README als offener Schritt. | Ohne Indexierung kein Ranking. **Erst prüfen.** |
| 2 | `impressum.html`/`datenschutz.html` haben noch gelbe Platzhalter, der Kontaktlink im Start ist `TODO`. | Vertrauens-/E-E-A-T-Signal fehlt; außerdem rechtlich nötig. |
| 3 | Lingua: keine JSON-LD, Seite sagt nur „Coming soon", kein Store-Link; nur 3× „offline", 0× Plattform. Kaum Suchbegriffe außer Mandarin/Japanese/Korean. | Lingua kann so nicht nach App-Begriffen ranken. |
| 4 | Cubamii: Inhalt gut, aber Begriffsvarianten fehlen („3D puzzle", „paint by numbers", „logic puzzle", „offline"). Titel enthält „nonogram" — gut. | Mittleres Potenzial, leicht zu heben. |
| 5 | Nur 3 Produktseiten + Legal. Keine erklärenden Inhalte (Anleitung, Ratgeber, FAQ). | Wenig Oberfläche für Long-Tail-Suchen und AI-Zitate. |
| 6 | Sitemap ohne `lastmod`, enthält Legal-Seiten (ok, aber ohne Nutzen); `/lingo/` ist nur JS/Meta-Refresh-Weiterleitung (kein echtes 301, GitHub Pages kann das nicht). | Kleinigkeit; `/lingo/` ist per Canonical abgefangen. |
| 7 | Katsumii lebt auf **katsumii.com** (eigene Domain, hier nur Abschnitt + Link). Linkkraft und Entität sind getrennt. Seite katsumii.com wurde hier **nicht** geprüft. | Strategiefrage (siehe 7). |
| 8 | Performance unklar: Start lädt ~20 Preloads, Canvas-Hero, Cubamii lädt ~480 kB three.js. Die PageSpeed-API war ausgelastet (429). | Core Web Vitals sind Ranking-Signal; mobil zuerst messen. |
| 9 | Reveal-Animationen (`.js`-Klasse): Inhalt kann bis zum Scrollen unsichtbar sein. Google rendert das meist korrekt, muss aber mit URL-Prüfung bestätigt werden. | Risiko für „Text nicht gesehen". |
| 10 | Kein BreadcrumbList, kein `sameAs`, kein Kontakt im Organization-Markup, kein `inLanguage`, keine Screenshots im App-Markup. | Schwächeres Entitätssignal. |

---

## 3. Strategie in einem Absatz

Drei Produkte, drei Suchabsichten, ein Markenanker. **Marke „Yunamii"** (einzigartiger Name, kaum Konkurrenz) wird die Entität, die alle Produkte verbindet. Jedes Produkt bekommt eine Seite, die die Kernfrage „Was ist das, für wen, was kostet es, wo bekomme ich es?" in den ersten Sätzen beantwortet (zitierfähig für AI Overviews), darunter Detailtiefe. Dazu wenige, wirklich nützliche Ratgeberseiten für Long-Tail-Begriffe, saubere Technik und Backlinks aus der Spiele-/Lern-Community. Die Google-Play-Seite ist für App-Namen oft das stärkere Ergebnis: sie wird als gleichwertiger SEO-Kanal behandelt.

---

## 4. Keyword- und Themencluster

Realistische Einschätzung: Der Kopfbegriff „nonogram" ist hart umkämpft (Play-Konkurrenz u. a. *3D Nonogram: Voxel Puzzles*, *PiKuBo*). Chancen liegen bei Marke + Long-Tail + Nische „carve/voxel".

| Produkt | Primär | Sekundär / Long-Tail |
|---|---|---|
| Marke | yunamii, yunamii studio | yunamii games, yunamii apps |
| Cubamii | cubamii, 3d nonogram android | 3d nonogram game, voxel puzzle game, 3d logic puzzle, paint by numbers 3d, how to solve 3d nonogram, nonogram offline (nur als „offline mit Premium“) |
| Lingua | yunamii lingua, learn mandarin with pictures | learn japanese with pictures app, learn hangul app, picture flashcards mandarin, offline language app no account, hiragana/katakana/hangul lernen (später) |
| Katsumii | katsumii, trading journal offline | offline trading journal desktop, trade journal no cloud, trading journal local data |

**Keine Keywords, die der Seite widersprechen (Korrektur 6. Dez 2026):** Cubamii zeigt in der Gratis-Version Werbung und läuft nur mit Premium komplett offline. „no ads" und „offline" dürfen deshalb nur mit „Premium" als Bezug auftauchen; „relaxing puzzle game no ads" wurde gestrichen. Lingua dagegen darf „offline, no account, no ads" nennen (Stand der Seite; vor Release gegen den Store-Build prüfen, Abschnitt 7).

**Titellänge:** Titel möglichst ≤ 60 Zeichen, sonst werden sie in den Suchergebnissen gekürzt. Am 6. Dez 2026 gekürzt: Lingua (64 → 49), Guides-Übersicht (64 → 55), Japanese-Guide (63 → 53), Mandarin-Guide (61 → 57).

**Markenrecht:** „Picross" (u. a. Nintendo) nicht als Keyword in Titel/Überschriften verwenden; beschreibend „nonogram" / „paint by numbers" nutzen. Das vor jeder Verwendung rechtlich prüfen lassen.

---

## 5. Maßnahmenplan

### Phase 0 — Fundament (Woche 1, Voraussetzung für alles)
1. **Search Console** als Domain-Property einrichten (TXT bei Cloudflare), Sitemap einreichen. Mit URL-Prüfung die 3 Produktseiten **indexieren lassen** und im „gerenderten HTML" prüfen, dass alle Texte sichtbar sind (Risiko 9).
2. **Bing Webmaster Tools** einrichten (Import aus Search Console möglich) und IndexNow aktivieren. Bing speist weitere Suchsysteme; nach öffentlicher Berichterstattung nutzen auch ChatGPT-Suche & Co. Bing-Daten, dazu gibt es von mir keinen Primärbeleg.
3. **Platzhalter schließen**: Impressum/Datenschutz ausfüllen, Kontaktadresse im Start einsetzen. Rechtlich nötig und Vertrauenssignal.
4. **Baseline messen**: PageSpeed Insights (mobil) für `/`, `/cubamii/`, `/lingua/`; Ergebnisse als Zahlen in dieses Dokument.
5. **Google-Play-Eintrag** prüfen: Website-Feld = `https://yunamii.com/cubamii/`; Titel/Kurzbeschreibung mit „3D nonogram"; Link zurück zur Site. Gegenseitige Verlinkung stärkt Entität.

**Stand (6. Dez 2026):**
- Search Console: Domain-Property `yunamii.com` per TXT-Eintrag bei Cloudflare verifiziert (Eintrag nicht löschen). Sitemap eingereicht, 16 URLs entdeckt. Indexierung beantragt für `/`, `/cubamii/`, `/lingua/`, `/guides/`; die übrigen Seiten kommen über die Sitemap. **Ausgangslage vor dem Antrag: keine Seite indexiert** (`/cubamii/` unbekannt, `/` „Discovered – currently not indexed“). Das „gerenderte HTML“-Prüfen (Punkt 1) steht noch aus, sinnvoll erst nach der ersten Indexierung.
- Bing: Site per Import aus der Search Console angelegt, Sitemap selbst eingereicht (Status „Processing“). IndexNow nicht aktiviert.
- Impressum ist bereits ausgefüllt (Punkt 3 erledigt); der Kontakt-Button auf der Startseite verweist auf `impressum.html#kontakt`, der TODO-Kommentar dort ist offen.
- Play (Cubamii): „nonogram“ steht schon in Titel, Kurz- und Langbeschreibung. Website-Feld von `https://yunamii.com` auf `https://yunamii.com/cubamii/` geändert (sofort veröffentlicht, Google nennt bis zu 1 Stunde bis zur Anzeige).
- Indexierung (URL-Prüfung, 6. Dez 2026, ca. 22:45): **indexiert** `/`, `/cubamii/` (Breadcrumbs: 1 gültiges Element), `/lingua/`, `/guides/`, `/guides/learn-hangul/`. **Nicht indexiert:** `how-to-solve-3d-nonogram`, `what-is-a-nonogram`, `mandarin-tones` („Discovered – currently not indexed“); `japanese-writing-systems` und `/press/` („URL is unknown to Google“). Der Seitenbericht zeigt noch „Processing data“. Tageskontingent für Indexierungsanträge ausgeschöpft („Quota Exceeded“); ob die Anträge für die Artikel noch registriert wurden, ist unsicher.
- Gecrawltes HTML `/cubamii/` (Punkt 1, teilweise): Head, Canonical, OG-Tags und JSON-LD (`MobileApplication`, `BreadcrumbList`) sind im gecrawlten HTML enthalten. Der Body war im Code-Viewer nicht vollständig lesbar, also nicht geprüft.
- Indexierung (URL-Prüfung, 9. Dez 2026): **15 von 16 Sitemap-URLs sind auf Google**, darunter alle fünf Artikel und `/press/`. Nur `/cubamii/privacy/` fehlt („URL is unknown to Google“, keine Sitemap als Quelle erkannt; Seite selbst in Ordnung: 200, kein noindex, Canonical gesetzt). Indexierung dafür am 9. Dez beantragt („added to a priority crawl queue“). Der Seitenbericht zeigt weiter „Processing data“.
- Leistung (28 Tage, Stand 9. Dez 2026): 86 Impressionen, 1 Klick, Ø Position 23,3. Alle Anfragen betreffen die Lingua-Ratgeber („hangul“ 22, „japanese writing“ 12, „hangul in korean“ 8, „mandarin tones“ 3); für „3d nonogram“ oder Cubamii noch keine Impressionen.
- Die zwei Nachrichten der Search Console (6. und 8. Dez) sind allgemeine Hinweise, keine Warnungen.
- Play (Cubamii): Tags auf Brain teaser, Brain training, Logic puzzle, Puzzle erweitert (6. Dez, ein Platz frei). Suche „3d nonogram“ im Play Store: Cubamii auf Platz 19 von 28; die 3D-Konkurrenz zeigt ebenfalls nur den Chip „Puzzle“, die Tags sind also kein Nachteil.
- Bing (9. Dez 2026): Sitemap „Success“, 16 URLs entdeckt. URL-Prüfung: nur `/` ist indexiert; `/cubamii/`, `/lingua/`, `/guides/`, `what-is-a-nonogram`, `how-to-solve-3d-nonogram` und `/press/` sind „Discovered but not crawled“ (entdeckt am 6. Dez). Alle 15 URLs außer `/` am 9. Dez über „URL Submission“ eingereicht (Kontingent 100 URLs/Tag, 85 übrig). Hinweis „Alt attribute missing, 15 Stellen“ auf `/` trifft nur bewusst leere `alt=""` bei Deko-Bildern (alle 41 Bilder haben ein alt-Attribut), keine Änderung nötig. „No Markup found“ auf `/` ist offen: das JSON-LD ist im Quelltext vorhanden, Bing zeigt es nicht an (Ursache ungeklärt).
- Stand 13. Dez 2026, Google: **alle 16 Sitemap-URLs indexiert** (URL-Prüfung), alle antworten live mit 200. Leistung (28 Tage): 516 Impressionen (9. Dez: 86), 2 Klicks (`/` und `/cubamii/`), CTR 0,4 %, Ø Position 45,7. Die meisten Impressionen bringen die Ratgeber (Hangul 227, Japanisch 134, Mandarin 101). Nonogramm-Anfragen: 22 Impressionen, `nonogram` 9 (Ø 9,4), `3d nonogram` 4 (Ø 17,5), `what is nonogram` 3; `3d nonogram game` noch ohne Impressionen. Länder: USA 167, GB 45, Kanada 33, Indien 28; Taiwan 0. Externe Links: nur 1 (von google.com auf `/cubamii/privacy/`). Keine neuen Nachrichten.
- Stand 13. Dez 2026, Bing: Webmaster Tools nicht geprüft (abgemeldet). Öffentliche Suche „yunamii cubamii“: yunamii.com auf Platz 1; Cubamii ist außerdem auf pixelpicked.com gelistet. Die `site:`-Abfrage lieferte unbrauchbare Treffer.
- Stand 13. Dez 2026, Play: 10+ Downloads, noch keine sichtbare Bewertung, Chip „Puzzle“. Suche „3d nonogram“: Platz 13 von 29 (unangemeldet; 8. Dez angemeldet Platz 19, nur bedingt vergleichbar). „Similar games“ zeigt jetzt Nonogramme.
- Offen: externe Verlinkungen (größte Lücke, siehe `SEO-OUTREACH.md`); Bewertungen und Installationen für Cubamii; Bing Webmaster Tools nach Anmeldung prüfen; IndexNow.
- **Baseline (6. Dez 2026, Laborwerte im Browser-Pane, ungedrosselt, kein PageSpeed-Score):** PageSpeed-API lieferte weiter 429, die Weboberfläche pagespeed.web.dev hing ohne Ergebnis. Gemessen wurde stattdessen per Performance-API der echten Seiten:

| Seite | TTFB | Load | Anfragen | Übertragen | CLS | LCP-Element |
|---|---|---|---|---|---|---|
| `/` | 148 ms | 1,0 s | 43 | 730 KB | 0,068 | dekoratives `ghost-kanji` (Text) |
| `/cubamii/` | 254 ms | 1,4 s | 32 | 674 KB | 0 | Hero-Absatz (Text) |
| `/lingua/` | 157 ms | 1,2 s | 30 | 907 KB | 0 | Hero-Absatz (Text) |

  Auf `/` stehen 22 `preload`-Links; größtes Bild `hero/tree.webp` mit 319 KB. LCP-/FCP-Zeiten (alle drei um 2,5–3,0 s, obwohl Load schon bei 1,0–1,4 s feuert) sind **nicht belastbar**: das ausgeblendete Pane malt nur verzögert. Echte Werte kommen aus der Search Console (Core Web Vitals) sobald genug Felddaten da sind, oder aus PageSpeed Insights, wenn das Kontingent zurück ist. Ergebnis der Messung: kein Hinweis auf ein konkretes Problem, daher **keine Performance-Änderung**; zu beobachten sind die Preloads auf `/` und CLS 0,068 (unter der Grenze von 0,1).

### Phase 1 — On-Page und Technik (Woche 2–4)
Alles klein und ohne Redesign, im Stil der bestehenden Seiten.

**Stand 6. Dez 2026 (umgesetzt, geprüft, committet `a27c292`, deployt):**
- Titel/Descriptions für Start, Cubamii und Lingua neu (Lingua nennt "iOS and Android").
- Cubamii: Abschnitt "Good to know" (`#faq`) mit Faktenblock und 9 FAQ (nur Aussagen, die schon auf der Seite stehen), Link "FAQ" in Menü.
- JSON-LD: Cubamii um Screenshots, Sprachen, Funktionen, Download-URL erweitert + BreadcrumbList; Start um Cubamii und Katsumii ergänzt; Lingua BreadcrumbList. Zunächst kein `sameAs`/`contactPoint`; `sameAs` mit dem GitHub-Profil kam am 6. Dez 2026 dazu (Phase 3), `contactPoint` bleibt offen.
- Internes Linking: Footer von Start, Cubamii, Lingua verlinken die jeweils anderen Produkte.
- `tools/build-sitemap.py` erzeugt die Sitemap mit `lastmod`. **Nach dem Commit erneut ausführen**, sonst tragen die geänderten Seiten noch das alte Datum.
- Nicht gemacht: Performance-Änderungen (erst nach Messung), Faktenblock auf Start und Lingua (Lingua erst nach Release-Fakten).

**Titel/Descriptions (Vorschlag, Zeichenlänge beachten)**
- Start: `Yunamii Studio — Calm games and focused apps` (Produkte im Titel statt nur Slogan).
- Cubamii: `Cubamii – 3D Nonogram Puzzle Game for Android | Yunamii`; Description seit 6. Dez 2026 mit „3D nonogram logic puzzle" (Begriff „logic puzzle" fehlte vorher in Title/Description).
- Lingua: `Yunamii Lingua – Learn Mandarin, Japanese, Korean` (Stand 6. Dez 2026, gekürzt auf ≤ 60 Zeichen; „with Pictures" steht in Description und H1; bei Release um „Android/iOS" ergänzen).
- Jede Description: Kernnutzen + Plattform + Preis/Modell (z. B. „free", „offline", „no account").

**Zitierfähiger Einstieg pro Produktseite**: direkt unter dem H1 ein sichtbarer Definitionssatz („Cubamii is a 3D nonogram for Android where you …") und ein **Faktenblock** (Plattform, Preis/Modell, Sprache, offline ja/nein, Entwickler, Stand/Version). Das nutzen Menschen und AI-Antworten gleichermaßen.

**FAQ-Abschnitt** je Produktseite (6–8 echte Fragen: Was ist ein 3D-Nonogramm? Ist es kostenlos? Braucht es Internet? Welche Android-Version? Datenschutz?). Sichtbar im Text, **kein** FAQPage-Markup (Google zeigt FAQ-Rich-Results nur noch eingeschränkt; der Nutzen liegt im Inhalt).

**Structured Data** (muss zum sichtbaren Text passen, keine erfundenen Bewertungen):
- Start: Organization um `sameAs` (GitHub, Play-Entwicklerseite, später YouTube/Social), `contactPoint` ergänzen; Katsumii/Cubamii/Lingua als Produkte verknüpfen.
- Cubamii: `MobileApplication` um `screenshot`, `inLanguage`, `featureList`, `downloadUrl`, `softwareVersion` erweitern. `aggregateRating` erst, wenn echte Play-Bewertungen existieren. Nach meinem Kenntnisstand setzt das Rich Result für Software-Apps Bewertungen voraus; vor dem Einbau in Googles aktueller Doku prüfen.
- Lingua: `MobileApplication`-Markup erst bei Release Anfang 2027 (README sieht das schon vor), dann mit `operatingSystem: "Android, iOS"`.
- Alle Unterseiten: `BreadcrumbList`.
- Mit Googles Rich-Results-Test und Schema-Validator prüfen.

**Sitemap**: `lastmod` ergänzen; `/lingo/` nicht listen (steht nicht drin, ok); neue Seiten pflegen. Empfehlung: kleines Skript `tools/build-sitemap.py` (wie die übrigen Tools), das aus den `canonical`-Links und Git-Datum die Sitemap erzeugt und fehlende Canonicals meldet.

**Internal Linking**: jede Produktseite verlinkt die beiden anderen und die Marke; Ratgeberseiten (Phase 2) verlinken auf ihr Produkt mit sprechendem Linktext (nicht „hier klicken").

**Performance** (nach Messung in Phase 0, nur wenn nötig): LCP-Element des Start-Heros identifizieren; Preloads auf das Nötige für den ersten Bildschirm beschränken (aktuell ~20); sicherstellen, dass `cube.js` die Sicht auf den Text nicht blockiert; keine Layout-Sprünge durch Reveal. Hosting ist GitHub Pages (`Cache-Control: max-age=600`, nicht änderbar). Echte Header/301-Weiterleitungen gäbe es nur mit Cloudflare-Proxy; entschieden: vorerst nicht (Abschnitt 7).

### Phase 2 — Inhalte (Monat 2–3)

**Stand 6. Dez 2026 (umgesetzt, geprüft, committet `3a88f11`, deployt, Seiten live):** Hub `/guides/` und fünf Artikel: Cubamii (3D-Nonogramm lösen mit Rechenbeispiel, Was ist ein Nonogramm), Lingua (Hangul, japanische Schriften, Mandarin-Töne), dazu `/press/`. Die Cubamii-Regeln stammen aus der In-App-Legende und dem Tutorial der App; die Lingua-Artikel behaupten über die App nur, was ihre Seite sagt. Verlinkt aus den Footern von Start, Cubamii, Lingua und aus zwei FAQ-Antworten. Der Katsumii-Artikel entfällt: Katsumii bleibt auf katsumii.com (Entscheidung Abschnitt 7), ein Journal-Ratgeber gehört dorthin.
Offen: Nutzungshinweis für Bilder auf `/press/` bestätigen, Lingua-Artikel haben noch keine Store-Links (kommen zum Release). Presse-Kontakt: entschieden, `/press/` nennt `yunamii_dev@outlook.com` (6. Dez 2026).
Neuer Ordner, z. B. `/guides/` — handgeschriebene statische Seiten im Site-Design. **Wenige, gute** Seiten statt Masse:

| Seite | Ziel-Suchabsicht | Verlinkt auf |
|---|---|---|
| How to solve a 3D nonogram (mit Beispiel-Block, Schritt für Schritt) | „how to solve 3d nonogram" | Cubamii |
| What is a nonogram? History, 2D vs. 3D | „what is a nonogram" | Cubamii |
| Hiragana, Katakana, Hangul: where to start | „learn hangul/hiragana" | Lingua |
| Mandarin tones explained with pictures | „mandarin tones" | Lingua |
| Why keep a trading journal (ohne Anlageberatung) | „trading journal benefits" | katsumii.com |

Regeln: eigenes Wissen/echte Beispiele aus den Apps (kein generischer KI-Text, den es überall gibt), Autor/Studio sichtbar, Datum „Updated", Bilder mit Alt-Text. Kein Anlagerat bei Katsumii (YMYL-nah).

**Presse-/Mediaseite** `/press/`: Kurzbeschreibung, Fakten, Logo, Icons, Screenshots zum Download. Erleichtert Berichte und korrekte Zitate.

### Phase 3 — Entität und Backlinks (laufend ab Monat 2)
Entwürfe (Community-Vorstellung, Verzeichnis-Kurztext, Blog-Mail, Videoskript, Bewertungshinweis) in [SEO-OUTREACH.md](SEO-OUTREACH.md). Nichts davon ist veröffentlicht oder abgeschickt.
- **Cubamii**: Release-Meldungen in Nonogram-/Logikrätsel-Communities (z. B. passende Subreddits, nach deren Regeln), itch.io/IndieDB-Eintrag, Android-Spiele-Verzeichnisse, mobile Spiele-Blogs. Persönlich anschreiben, kein Linkkauf, kein Massenversand.
- **Lingua**: Lernforen/-communities zu Japanisch/Koreanisch/Mandarin, nach Release. Keine Warteliste: die inaktiven „Notify me"-Buttons wurden am 6. Dez 2026 von der Lingua-Seite entfernt (Entscheidung), die Seite kündigt nur „Coming soon" an.
- **Katsumii**: eigene Strategie auf katsumii.com (Trading-Journal-Communities, Verzeichnisse).
- **YouTube**: Kurzvideo „Cubamii in 30 Sekunden" und Lingua-Demo; Videos erscheinen in Suche und AI-Antworten, YouTube-Kanal ist zusätzliches `sameAs`.
- **Google Play**: Bewertungen aktiv, aber ehrlich einsammeln (In-App-Hinweis nach Erfolgserlebnis, keine Prämien für Bewertungen). Später daraus `aggregateRating`.
- Konsistente Faktenangaben überall (Name, Beschreibung, Preis, Android-Version), damit AI-Systeme keine widersprüchlichen Daten sehen.

### Phase 4 — Sprachen (zurückgestellt)
Entschieden: nur Englisch (Abschnitt 7). Falls später doch Deutsch: Produktseiten unter `/de/…` mit `hreflang` inkl. `x-default`, Play-Eintrag lokalisieren.

---

## 6. Messung

| Kennzahl | Quelle | Ziel nach 3 Monaten (Richtwert) |
|---|---|---|
| Indexierte Seiten | Search Console → Seiten | alle 8 relevanten URLs indexiert |
| Marken-Suche „yunamii" | Search Console / manuell | Start auf Platz 1 |
| „cubamii" | manuell | Site und Play-Eintrag in Top 3 |
| Impressionen/Klicks gesamt | Search Console → Leistung | steigende Kurve; Query-Liste für neue Inhalte nutzen |
| AI-Sichtbarkeit | Search Console → Bericht zu AI-Funktionen | Impressionen aus AI Overviews/AI Mode > 0 |
| Core Web Vitals | Search Console + PageSpeed | LCP < 2,5 s, CLS < 0,1, INP < 200 ms (mobil) |
| Play-Installs aus der Site | Play Console (Referrer-Parameter am Link, z. B. `&referrer=utm_source%3Dyunamii_site`) | nachvollziehbar |
| Backlinks | Search Console → Links | 10+ thematisch passende Verweise |

Analytics: entschieden ist Search Console ohne weiteres Tracking, die Datenschutzerklärung bleibt so. Ein späteres Tracking (auch cookielos) würde eine Anpassung von `datenschutz.html` erfordern.

---

## 7. Entscheidungen (6. Dez 2026)
1. **Katsumii**: bleibt auf katsumii.com. Beidseitig verlinken, per `sameAs`/`parentOrganization` mit Yunamii verbinden. Kein Umzug.
2. **Sprache**: nur Englisch. Phase 4 (`/de/`) entfällt vorerst.
3. **Analytics**: nur Search Console (und Bing Webmaster Tools). Kein weiteres Tracking, `datenschutz.html` bleibt unverändert.
4. **Cloudflare-Proxy**: vorerst nein. `/lingo/` bleibt JS-/Meta-Weiterleitung. Neu bewerten, wenn die Messung in Phase 0 Header- oder Cache-Probleme zeigt.
5. **Lingua-Zeitplan**: Release Anfang 2027 auf **iOS und Android** (genaues Datum und Store-Links offen). Folgen:
   - Jetzt (Dez 2026): Seite als "Coming soon" indexierbar halten, Beschreibung um "iOS and Android" ergänzen; keine Warteliste, die "Notify me"-Buttons sind entfernt (Entscheidung 6. Dez 2026). Kein App-Markup und keine Store-Links, solange es keine Store-Seiten gibt.
   - 4–6 Wochen vor Release: Ratgeberseiten für Lingua (Hangul, Hiragana, Mandarin-Töne) veröffentlichen, damit sie bis zum Start indexiert sind; Presseseite mit Lingua-Assets.
   - Zum Release: `MobileApplication`-Markup (`operatingSystem: "Android, iOS"`), App-Store- und Play-Links, Titel auf Store-Variante umstellen, Sitemap-`lastmod` aktualisieren, Search-Console-Indexierung anstoßen, Store-Listings mit der Site verlinken.
   - Datenschutz-Aussage "offline, no account, no ads" vor dem Release gegen den Store-Build prüfen (steht auch in der README).

## 8. Nicht geprüft / Annahmen
- Indexierungsstatus und Rankings: nicht belegbar ohne Search Console. Das verwendete Suchwerkzeug ist US-only und kein Google-Index.
- Core Web Vitals: PageSpeed-API lieferte HTTP 429, die Weboberfläche hing. Es gibt nur ungedrosselte Laborwerte aus dem Browser-Pane (Phase 0, Stand), keine Felddaten und keinen Score; LCP-/FCP-Zeiten daraus sind nicht belastbar.
- katsumii.com und der Play-Eintrag wurden nicht geprüft.
- Wettbewerbsangaben stammen aus einer einzelnen Suche und sind Stichproben, keine Marktanalyse.
- Statements zu Bing/ChatGPT beruhen auf allgemeiner Berichterstattung, nicht auf Primärquelle.

## 9. Reihenfolge, wenn nur wenig Zeit ist
1. Search Console + Indexierung der 3 Produktseiten
2. Impressum/Datenschutz/Kontakt vervollständigen
3. Play-Eintrag ↔ Site verlinken
4. Titel, Definitionssatz und Faktenblock je Produktseite
5. JSON-LD ergänzen + Sitemap mit `lastmod`
6. Erste zwei Ratgeberseiten (3D-Nonogramm lösen, Hangul-Start)
