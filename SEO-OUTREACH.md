# Cubamii: Entwürfe für Phase 3 (Backlinks und Entität)

Entwürfe zum Anpassen und Selbst-Absenden. Alle Aussagen stammen von der Cubamii-Seite oder aus dem Play-Eintrag (Stand 6. Dez 2026). Nichts davon ist veröffentlicht oder abgeschickt.

**Vor jedem Beitrag prüfen:** die Regeln der jeweiligen Community zu Eigenwerbung (viele verlangen vorherige Teilnahme oder erlauben Selbstvorstellungen nur in einem Thread). Ich habe keine Regeln und keine Namen konkreter Communities geprüft; die Auswahl unten sind Suchbegriffe, keine verifizierten Adressen.

Grundsatz: eine ehrliche Vorstellung mit echtem Nutzen für die Leser, kein Massenversand, kein Linkkauf, keine Bewertungen gegen Gegenleistung.

---

## 1. Vorstellung in Nonogram-/Logikrätsel-Communities

Wo suchen: Foren, Subreddits und Gruppen zu „nonogram“, „logic puzzles“, „puzzle games“ (Suche dort selbst nach aktiven Orten und lies deren Regeln).

**Titel (Varianten)**
- I made a nonogram in 3D: you carve a block of cubes to reveal a hidden model
- A 3D take on nonograms for Android (free, offline, no account)

**Text (ca. 120 Wörter, englisch)**

> I've been working on Cubamii, a nonogram in three dimensions. Each puzzle is a block of cubes hiding a small voxel model. The number on a cube face tells you how many cubes in that row belong to the model, and the outline around it tells you whether they form one group (no frame), exactly two (circle) or three or more (square). You remove the cubes that don't belong, mark the ones that stay, and the model appears in colour.
>
> It's free to play, works offline and needs no account. There is an X-ray view, a hint that first shows you the row and then the cube, and undo. I wrote a short guide on how to solve one step by step: https://yunamii.com/guides/how-to-solve-3d-nonogram/
>
> Play Store: https://play.google.com/store/apps/details?id=com.cubamii.game
>
> I'd like to hear which clue rules or modes you'd want in a puzzle like this.

Hinweis zur Rolle: Schreib im Text, dass du der Entwickler bist. Das ist in den meisten Communities Pflicht und wirkt glaubwürdiger.

**Zweiter Beitrag, später (kein Werbetext):** das Rechenbeispiel aus dem Ratgeber als Frage oder Rätsel an die Community („Hier ist eine Reihe mit Hinweis 3 mit Rahmen: wo liegen die Würfel?“).

---

## 2. Verzeichnisse und Einträge

| Ziel | Aufwand | Anmerkung |
|---|---|---|
| itch.io (Spieleseite mit Link zum Play-Eintrag) | gering | Beschreibung aus dem Play-Text übernehmen, Link auf `https://yunamii.com/cubamii/` |
| IndieDB / ähnliche Indie-Verzeichnisse | gering | Regeln zu Mobile-Titeln vorher lesen |
| Spiele-Blogs und Rätselspiel-Newsletter | mittel | persönlich anschreiben, Pressekit `https://yunamii.com/press/` verlinken |
| Wikipedia „Nonogram“ | nicht anstreben | Eigenwerbung wird dort entfernt |

Konsistenz: überall derselbe Name („Cubamii“), dieselbe Kurzbeschreibung und derselbe Link. Play-Titel ist bereits „Cubamii: 3D Nonogram Puzzles“.

**Kurzbeschreibung für Verzeichnisse (ca. 40 Wörter)**

> Cubamii is a 3D nonogram puzzle game for Android. Read the numbers around a block of cubes, chisel away the empty ones and reveal a hidden model: animals, vehicles, landmarks and dioramas. Free to play, offline, no account.

---

## 3. Mail an Blogs (kurz)

> Subject: Cubamii, a nonogram in 3D (Android, free)
>
> Hi <Name>,
>
> I'm the developer of Cubamii, a 3D nonogram for Android: you carve a block of cubes to uncover a hidden model, guided by numbers on each face. It's free, offline and has no account.
>
> A press kit with screenshots, icon and short descriptions is here: https://yunamii.com/press/. If you'd like a code or a quick walkthrough, tell me what would help.
>
> <Name>, <Studio>

Nur an Adressen senden, die du wegen konkreter Artikel ausgesucht hast. Pro Person eine Mail, keine Serienmail. Die Mail-Adresse (Absender) ist die offene Entscheidung zum Presse-Kontakt.

---

## 4. Video „Cubamii in 30 Sekunden“

Hochkant 9:16 oder quer 16:9; ohne Voice-over möglich, mit kurzen Untertiteln.

| Sek. | Bild | Text/Untertitel |
|---|---|---|
| 0–4 | Ein dichter Würfelblock, Kamera dreht langsam | „A nonogram, but in 3D.“ |
| 4–10 | Zahl auf einer Würfelfläche wird markiert, dann Reihe hervorgehoben | „Numbers tell you which cubes belong.“ |
| 10–18 | Meißel entfernt Würfel Reihe für Reihe | „Chisel away the rest.“ |
| 18–25 | Letzter Würfel, das Modell erscheint farbig (z. B. der Fuchs) | „Hidden inside: a fox.“ |
| 25–30 | Logo, Play-Badge | „Cubamii. Free on Google Play.“ |

Titel: *Cubamii in 30 seconds: a 3D nonogram for Android*. Beschreibung: erster Satz = Definitionssatz aus der Site, danach die zwei Links (Play, `https://yunamii.com/cubamii/`). Kanal-Link später als `sameAs` in den Organization-Markup der Startseite.

Nur Aufnahmen aus dem echten Spiel verwenden.

---

## 5. Bewertungen ehrlich sammeln

Idee für einen In-App-Hinweis, einmalig, nach einem Erfolgserlebnis (z. B. nach dem 5. gelösten Modell), nie nach einem Fehler und ohne Belohnung:

> Enjoying Cubamii? A short rating on Google Play helps other puzzle fans find it.  [Rate]  [Not now]

Technisch über die Google-Play-In-App-Review-API; das ist eine Änderung in der App und gehört in das App-Projekt, nicht in diese Website. `aggregateRating` kommt erst auf die Seite, wenn echte Bewertungen existieren und die aktuelle Google-Doku es für Software-Apps verlangt.

---

## 6. Nach jedem Schritt

- Neue Profil-URLs (Kanal, itch.io) im Organization-JSON-LD als `sameAs` ergänzen.
- In der Search Console unter „Links“ beobachten, welche Verweise ankommen.
- Faktenangaben (Preis-Modell, Plattform, Sprachen) überall gleich halten.
