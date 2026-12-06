"""Build the portable gallery with every original PNG embedded unchanged."""
import argparse
import base64
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONCEPTS = [
    ("Ensō Horizon", "Japanische Reduktion. Ein Kreis mit Charakter.", "Tuschepartikel, ruhige Typografie und ein einzelner roter Akzent. Der Ensō verbindet japanische Zurückhaltung mit einer klaren Produktübersicht.", "Partikel reagieren dezent auf Maus und Berührung.", "Japanisch", "SVG · Canvas", "japan", "1e75bbaf-cbbf-452c-bcc9-8478dc7ca00f"),
    ("Quantum Field", "Technische Präzision wird visuelle Poesie.", "Ein fein gezeichnetes Interferenzfeld trifft auf kraftvolle Typografie. Petrol, Eisblau und ein warmer Lichtpunkt setzen den technischen Schwerpunkt.", "Das Wellenfeld verformt sich sanft beim Erkunden.", "Quantum", "Canvas · WebGL", "cosmos", "882d7763-f6b6-422c-9549-94df8d847f25"),
    ("Lunar Atlas", "Ein stiller Blick in neue Welten.", "Ein monumentaler Mond, eine kupferne Umlaufbahn und großzügige Abstände. Kosmische Tiefe in einer ruhigen, editorialen Gestaltung.", "Langsame Orbitbewegung und räumliche Tiefe beim Scrollen.", "Kosmisch", "WebGL · Texturen", "cosmos", "3d3c9b7d-23dd-45a7-ab70-b99a79ff8178"),
    ("Kintsugi Circuit", "Digitale Handwerkskunst mit goldenen Nähten.", "Helle Keramik und dunkler Stein, verbunden durch feine goldene Bruchlinien. Ein skulpturaler Ansatz mit spürbarer Materialität.", "Versetzte Schichten verschieben sich leicht beim Scrollen.", "Japanisch", "3D · Materialien", "japan", "259f0880-2687-4f93-9bb6-f63f376ba12a"),
    ("Ma — Light Architecture", "Raum, Licht und bewusst gesetzte Leere.", "Gestaffelte architektonische Flächen führen den Blick ins Licht. Eine besonders ruhige Richtung mit räumlicher Wirkung.", "Sanfte Perspektivverschiebung und wandernde Lichtkanten.", "Architektur", "CSS 3D · WebGL", "japan", "310394e8-71cf-4cdc-893b-a4481d90cb04"),
    ("Orbital Index", "Die Produkte bilden ein eigenes Universum.", "Ein orbitaler Produktindex mit klar beschrifteten Knoten. Auf dem Desktop räumlich, auf dem Smartphone als vertikale Übersicht gedacht.", "Produktknoten reagieren auf Auswahl und Hover.", "Kosmisch", "SVG · Canvas", "cosmos", "97b80942-90b0-46ce-8dda-585a62545682"),
    ("Galactic Engine", "Ein Kosmos aus Punkten und Umlaufbahnen.", "Eine berechnete Spiralgalaxie mit einfachen Planeten und feinen Orbits. Die Produkte bekommen ihren eigenen Platz im System.", "Sternspirale rotiert langsam, Planeten kreisen, dezente Parallaxe.", "Galaxie", "WebGL · Canvas", "cosmos", "4eea97e9-d8df-46aa-a908-d4c98506db35"),
    ("Bonsai Algorithm", "Organisch gewachsen. Präzise gezeichnet.", "Ein algorithmischer Bonsai aus geschwungenen Ästen und geometrischen Blättern. Persönlich, ruhig und deutlich japanisch inspiriert.", "Äste wachsen, schwingen leicht und reagieren auf Berührung.", "Bonsai", "SVG · Canvas", "japan", "68659800-8aaf-4f6c-b0c9-948af66e083b"),
    ("Zen Contours", "Linien schaffen Ruhe und Ordnung.", "Ein mathematisches Konturfeld erinnert an einen geharkten Zen-Garten. Feine Linien und freie Flächen erzeugen Tiefe ohne Bildtexturen.", "Konturen fließen um den Cursor und finden in ihre Form zurück.", "Zen", "SVG · Canvas", "japan", "adcceebd-01bc-4698-b4b4-9a0992f5031c"),
    ("Shōji Matrix", "Neue Perspektiven durch bewegliche Flächen.", "Transparente Ebenen, präzise Rahmen und warme Lichtspalten. Die räumliche Komposition übersetzt Shōji in eine digitale Oberfläche.", "Flächen verschieben und öffnen sich beim Scrollen.", "Architektur", "CSS 3D", "japan", "3364a7e5-d965-488d-8a63-c0ce2b130c37"),
    ("Gravity Lens", "Ein Gedanke mit Anziehungskraft.", "Eine dunkle Linse krümmt ein feines Koordinatengitter. Wenige geometrische Elemente machen einen berechenbaren Effekt sichtbar.", "Die Linse folgt dezent dem Cursor und verformt das Gitter live.", "Quantum", "WebGL-Shader", "cosmos", "6ff93794-c9af-4b87-92f9-1b31e0871541"),
    ("Origami Dynamics", "Aus einer Fläche wird eine neue Form.", "Eine abstrakte Faltung aus klaren geometrischen Ebenen. Licht, Schatten und ein korallroter Akzent geben der Komposition ihren Charakter.", "Flächen entfalten sich beim Scrollen und neigen sich zum Cursor.", "Origami", "WebGL · SVG", "japan", "0c67b35c-3c04-4e1f-8236-435cae6a2585"),
]

EXPLORATIONS = json.loads((ROOT / "reference/design-options/concepts-13-18-prompts.json").read_text(encoding="utf-8"))
CONCEPTS.extend((c["title"], c["tagline"], c["description"], c["motion"], c["tag"], c["tech"], c["category"], c["image_id"]) for c in EXPLORATIONS["concepts"])

def build(image_directory: Path, output: Path):
    template = (ROOT / "tools/design-gallery.template.html").read_text(encoding="utf-8")
    cards, metadata = [], []
    for number, values in enumerate(CONCEPTS, 1):
        title, tagline, description, motion, tag, tech, category, image_id = values
        source = image_directory / f"exec-{image_id}.png"
        data_uri = "data:image/png;base64," + base64.b64encode(source.read_bytes()).decode("ascii")
        e = html.escape
        code_first = number >= 7
        cards.append(f'''<article class="concept" data-id="{number}" data-category="{category}" data-code="{str(code_first).lower()}">
  <div class="concept-top"><span class="index">{number:02d}</span><h2>{e(title)}</h2><button class="favorite icon-button" data-favorite="{number}" aria-label="{e(title)} als Favorit merken" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1.1 6.2-5.6-3-5.6 3 1.1-6.2L3 9.6l6.2-.9Z"/></svg></button></div>
  <button class="artwork" data-open="{number}" aria-label="{e(title)}: Mockup vergrößern"><img id="image-{number}" src="{data_uri}" alt="{e(title)}: Designstudie mit Light Mode, Dark Mode und mobiler Ansicht" width="1536" height="1024" loading="{'eager' if number <= 2 else 'lazy'}" decoding="async"><span class="image-action" aria-hidden="true">Entwurf öffnen <span>↗</span></span></button>
  <div class="concept-copy"><div class="tags"><span>{e(tag)}</span>{'<span class="code-tag">Code-first</span>' if code_first else ''}{'<span class="new-tag">Neu</span>' if number >= 13 else ''}<span class="tech">{e(tech)}</span></div><h3>{e(tagline)}</h3><p>{e(description)}</p><div class="motion"><span class="motion-dot" aria-hidden="true"></span><p><span>Animationsidee</span>{e(motion)}</p></div></div>
</article>''')
        metadata.append({"id": number, "title": title, "description": description, "motion": motion, "tech": tech, "code": code_first})
    fonts = []
    for family, filename, style in [
        ("DM Sans", "DMSans-normal-300-700-latin.woff2", "normal"),
        ("Fraunces", "Fraunces-normal-300-640-latin.woff2", "normal"),
        ("Fraunces", "Fraunces-italic-300-640-latin.woff2", "italic"),
    ]:
        encoded = base64.b64encode((ROOT / "site/assets/fonts" / filename).read_bytes()).decode("ascii")
        fonts.append(f"@font-face{{font-family:'{family}';font-style:{style};font-weight:300 700;font-display:swap;src:url(data:font/woff2;base64,{encoded}) format('woff2');}}")
    document = template.replace("/* __FONTS__ */", "\n".join(fonts)).replace("<!-- __CARDS__ -->", "\n".join(cards)).replace("/* __CONCEPTS__ */[]", json.dumps(metadata, ensure_ascii=False))
    replacements = {"__COUNT__": str(len(CONCEPTS)), "__COUNT_WORD__": {12: "Zwölf", 18: "Achtzehn"}.get(len(CONCEPTS), str(len(CONCEPTS))), "__JAPAN__": str(sum(c[6] == "japan" for c in CONCEPTS)), "__COSMOS__": str(sum(c[6] == "cosmos" for c in CONCEPTS)), "__CODE__": str(sum(c["code"] for c in metadata)), "__NEW__": str(max(0, len(CONCEPTS) - 12))}
    for token, value in replacements.items():
        document = document.replace(token, value)
    output.write_text(document, encoding="utf-8")
    print(f"Built {output}: {len(cards)} original images, {output.stat().st_size / 1024 / 1024:.1f} MiB; no external assets.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image_directory", nargs="?", type=Path, default=ROOT / "reference/design-options/images")
    parser.add_argument("--output", type=Path, default=ROOT / "design-options-gallery.html")
    args = parser.parse_args()
    build(args.image_directory, args.output)
