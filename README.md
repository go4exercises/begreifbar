# Startseite `begreifbar.ch`

Dieses Repo ist die **einzige Quelle** der Startseite und zugleich ihre
Auslieferung über GitHub Pages: `main` / Wurzel, `CNAME` = `begreifbar.ch`,
Enforce HTTPS an. Ein eigenes Repo, weil GitHub Pages eine Domain an genau ein
Repo bindet und die Lehrmittel je an ihrem eigenen hängen: `mathe.begreifbar.ch`
(`tals-mathe`), `physik.begreifbar.ch` (`tals-physik`), `sek1-mathe.begreifbar.ch`
(`sek1-mathe`) und `ea-mathe.begreifbar.ch` (`ea-mathe`). Die Seite hat keine
Abhängigkeiten in die Fach-Repos und keine Drittanbieter.

## Inhalt

| Datei | Zweck |
|---|---|
| `index.html` | die Startseite, CSS inline. Seit 24.12.2026 bewusst knapp: Titel mit zwei Sätzen Einleitung, vier gleiche Kacheln (Mathematik Sek 1 · Petrol, Mathematik EA · Aubergine, Mathematik BM TALS · Blau, Physik BM TALS · Bernstein; je ein Link auf die Subdomain) und darunter zwei kleine Kästen, deren Ziele in diesem Repo liegen: «Aktuelles» (`advent/`, `projektwoche/`) und «Prüfungen · im Aufbau» (ein einziger Link auf `pruefungen/`, bewusst ohne Direktlinks auf einzelne Prüfungen). Unten rechts seit 01.01.2027 die grosse Kachel «So funktioniert begreifbar» mit dem Modell als Bild (`anleitung/treppe.svg`) |
| `anleitung/` | «So funktioniert begreifbar» (seit 01.01.2027): welches der vier Lehrmittel für wen (`#lehrmittel`), welche Lernform wofür (`#lernen`, gegliedert wie die Startseiten von Mathe und Physik in Lernen, Üben, Automatisieren, Verknüpfen) und dasselbe Bild mit Stichworten für Lehrpersonen (`#unterrichten`, Umschalter). Schaubild statt Text (Wunsch des Auftraggebers): ab 900 px ein drehbares 3D-Modell (Treppe aus CSS-Quadern, ohne Bibliothek; Boden = Kompetenzmatrix, Deckflächen blau und braun = Mathe und Physik), dazu die flache Übersicht, am Handy nur diese. Texte und Links stehen nur in den Karten der Übersicht, das Skript baut das Modell daraus. **Reihenfolge beim Lernen überall: Präsentation, Themenseite, Leitprogramm, Clips** (Entscheid vom 01.01.2027; gilt auch für `.wege` auf der Startseite). **Einzige Stelle, an der die Lernformen erklärt werden.** Die drei Anker sind Ziele aus den Lehrmitteln, nicht umbenennen. Erreichbar über die grosse Kachel der Startseite, `ueber/` und das Menü «Über» der Lehrmittel (Entscheid des Auftraggebers, 01.01.2027) |
| `ueber/` | «Über begreifbar»: für wen, Link auf `anleitung/`, Lizenz, Entstehung (Link auf `projektwoche/werkstatt/`), Kontakt. Verlinkt im Fuss der Startseite, der Prüfungsseite und ihrer drei Unterseiten. Nimmt unter «Was es kostet» die Originalaufgaben und PDF der Aufnahmeprüfungen von CC BY-NC aus — wegfallen lassen, falls diese je entfernt werden |
| `pruefungen/` | Prüfungen, seit 24.12.2026: `index.html` mit einem Abschnitt je Prüfung — Mathematik `#mathe-aufnahme`, `#mathe-bm`, `#mathe-passerelle`, `#mathe-matura`; Physik `#physik-bm`, `#physik-passerelle`, `#physik-matura`. Im Kopf steht «im Aufbau» — entfernen, wenn die Seite gefüllt ist, ebenso «im Aufbau» im Kasten der Startseite. **Aufnahmeprüfung BM:** Tabelle Kanton × Jahr mit den letzten vier Prüfungen je Kanton, je Zelle die Präsentation und darunter die Originalprüfung als PDF, zuunterst die Quellenangaben. **Passerelle und Matura** (Aufbau seit 28.12.2026): zuerst die vier Trainingsprüfungen als Knöpfe (`.training`), dann der Direktlink auf das Antragsformular des SBFI für genau diese Prüfung (Download mit Passwort), dann «Meine Lösungen» auf der Unterseite `mathe-matura/`, `mathe-passerelle/` oder `physik-matura/` (je eine `index.html` mit der Tabelle Jahr × Frühling/Sommer, fehlende Prüfung als «—»). Die Abschnitte `#mathe-bm`, `#physik-bm` und `#physik-passerelle` zeigen «Folgt.». Aufbau als Raster `.raster`: links Mathematik, rechts Physik, gleiche Prüfungsart auf gleicher Höhe (Klassen `r1`–`r4`; an der Aufnahmeprüfung BM wird Physik nicht geprüft, dort steht nur dieser Hinweis, `#physik-aufnahme`); am Handy zuerst alle Mathematik, dann alle Physik. Gemeinsames CSS der vier Seiten: `pruefungen/pruefungen.css`. Bewusst **kein** Link auf private Sammlungen wie arndludwig.de: das SBFI schränkt den Zugang unter Berufung auf das URG ausdrücklich ein |
| `pruefungen/mathe-aufnahme/` | Aufnahmeprüfung BM, Mathematik: 16 Präsentationen `<jahr>-<kanton>.html`, je Kanton die letzten vier veröffentlichten Prüfungen (Stand 28.12.2026): Zürich 2026–2023 (Serie E, BM2), Bern 2025, 2024, 2023 und 2021 (2022 bietet die gibb nicht an), Aargau 2025–2022 (BM2), Schaffhausen 2025–2022. **Mit den Originalaufgaben** im Wortlaut (`.orig`) und mit nachgezeichneten Abbildungen. Acht stammen aus `BM-Aufnahmepruefungen-Mathematik-2023-2026-1.zip` (Fassung des Auftraggebers), acht sind am 28.12.2026 nach denselben Vorlagen gebaut (Zürich 2024 und 2023, Bern 2023 und 2021, Aargau 2023 und 2022, Schaffhausen 2024 und 2022). Angepasst wie `mathe-matura/`; auf der Titelfolie unter «Quelle» Links auf das PDF und die Seite des Herausgebers und der Satz zu den Rechten. Alle Teilaufgaben nachgerechnet und mit der Lösung des Herausgebers verglichen; Versehen der Schlüssel sind auf den Folien vermerkt. **Gegenüber dem ZIP korrigiert — bei einer Neulieferung wieder prüfen:** BM-Stufe in `claude:search` (Bern 2024 und 2025, Schaffhausen 2023); «Versehen des Schlüssels» auf der Titelfolie nicht mehr als abschliessende Zahl (Bern, Aargau 2025); Schriftbild von Einheiten und Variablen (Bern 2024 2a, 2025 4c und 5c; Aargau 2024 und 2025 12; Schaffhausen 2023 mit Hilfsmitteln 6); «≈» vor exakten Werten (Aargau 2025 1c); Zürich 2025 8b, 11b; Frage zum Rabattregler und Bezeichnung der Trapezfläche (Schaffhausen 2025 mit Hilfsmitteln 4b, 5a); Koordinatensystem mit Hilfsmitteln 3a in Einerschritten wie im Original (Schaffhausen 2023, 2025) |
| `pruefungen/mathe-aufnahme/original/` | die Originalprüfungen als PDF, unverändert von den Seiten der Herausgeber übernommen (28.12.2026), rund 20 MB: `<jahr>-<kanton>.pdf`, Schaffhausen 2023–2025 je `-ohne-hilfsmittel` und `-mit-hilfsmitteln`; Schaffhausen 2022 enthält beide Teile, Bern 2021 auch die Lösungen. Die Rechte liegen bei den Herausgebern, **nicht** unter CC BY-NC; Zürich: «Eine kommerzielle Verwendung bedarf der Bewilligung der Prüfungskommission», die übrigen PDF tragen keinen Vermerk zur Verwendung. Eine ausdrückliche Bewilligung liegt nicht vor |
| `pruefungen/mathe-matura/` | Schweizerische Maturitätsprüfung Mathematik, normales Niveau, 2020–2026, je Frühling und Sommer: 14 Präsentationen (`<jahr>-fruehling.html`, `<jahr>-sommer.html`) aus `~/Matura-Mathematik-Praesentationen-2020-2026.zip`, Fassung des Auftraggebers. Angepasst: Dateinamen gekürzt, Google Fonts durch `pruefungen/schriften.css` (Atkinson Hyperlegible, Bitter in `/schriften/`) und KaTeX-CDN durch `pruefungen/katex/` ersetzt, Favicon ergänzt; die Übersichtsseite des ZIP ist durch `pruefungen/mathe-matura/index.html` ersetzt. Sie öffnen im neuen Tab |
| `pruefungen/mathe-passerelle/` | Schweizerische Ergänzungsprüfung Passerelle, Mathematik, 2020–2026: 13 Präsentationen (Frühling 2026 gibt es nicht) aus `Passerelle-Mathematik-Praesentationen-2020-2026.zip` (26.12.2026, Fassung des Auftraggebers); gleich angepasst wie `mathe-matura/` |
| `pruefungen/physik-matura/` | Schweizerische Maturitätsprüfung Physik, Grundlagenfach, 2024–2026: 6 Präsentationen aus `Matura-Physik-Praesentationen-2024-2026.zip` (26.12.2026, Fassung des Auftraggebers); gleich angepasst wie `mathe-matura/` |
| **Urheberrecht Prüfungen** | **Matura und Passerelle: keine Originalaufgabentexte veröffentlichen** (Entscheid des Auftraggebers, 26.12.2026). Ausnahme seit 28.12.2026 sind die Aufnahmeprüfungen BM (Zeile `pruefungen/mathe-aufnahme/`). In allen 33 Präsentationen nach Jahr in `mathe-matura/`, `mathe-passerelle/` und `physik-matura/` (nicht in den Trainingsprüfungen, die haben eigene Aufgaben) ist darum jeder Block `.orig` (Aufgabentext, Kontext, fachspezifische Anweisungen) durch den Satz «Die Aufgabenstellung steht in der Originalprüfung.» ersetzt (auf der Folie `#anweisungen`: «Die fachspezifischen Anweisungen stehen …»); es bleiben eigene Kurztitel, Punkte, Tipps, Visualisierungen, Lösungsschritte und Resultate. Die gelieferten ZIP enthalten die Originaltexte noch — **neue oder neu gelieferte Präsentationen von Matura und Passerelle vor dem Einbinden gleich behandeln** (Inhalt von `.orig` ersetzen, das Element selbst stehen lassen, sonst zeigt die Folie «null»; «Originaltext»/«Originalwortlaut» in Etikett, `claude:search` und Hinweiszeile anpassen). Offen: nachgezeichnete Originalabbildungen in den Visualisierungen, und der Commit `7e9931c` (Mathematik-Matura mit Originaltext) liegt in der gepushten Git-Geschichte |
| `pruefungen/*/training-1.html` … `training-4.html` | **Zwölf Trainingsprüfungen** (26.12.2026), je vier in `mathe-matura/`, `mathe-passerelle/` und `physik-matura/`: eigene Aufgaben von begreifbar.ch, kein Originaltext. Aufbau, Themenfolge, Lernziele und Punkte je Aufgabe folgen je einer der vier jüngsten Prüfungen (Matura Mathematik und Physik: 1 = Sommer 2026, 2 = Frühling 2026, 3 = Sommer 2025, 4 = Frühling 2025; Passerelle: 1 = Sommer 2026, 2 = Sommer 2025, 3 = Frühling 2025, 4 = Sommer 2024), mit eigenen Einkleidungen, Zahlen, Figuren und meist anderer Fragerichtung. **Beim Ändern den Abstand zum Original wahren:** blosses Austauschen von Zahlen genügt nicht. Lösbar mit Formelsammlung und den zugelassenen einfachen Taschenrechnern (kein Gleichungslöser, keine Grafik). Gleiches Foliengerüst und dieselbe Engine wie die übrigen Präsentationen, aber `.orig` enthält hier den eigenen Aufgabentext. Alle Resultate nachgerechnet und in einem zweiten Durchgang unabhängig gelöst (check-quali); Zeitbedarf geschätzt, nicht mit Lernenden erprobt. Die Dateien sind die Quelle, sie werden direkt bearbeitet. Verlinkt als Knöpfe `.training` zuoberst im jeweiligen Abschnitt |
| `pruefungen/katex/` | KaTeX 0.16.9 (MIT, `LICENSE` daneben) aus dem npm-Paket: `katex.min.js`, `katex.min.css`, `auto-render.min.js` und die woff2-Schriften — für alle Präsentationen unter `pruefungen/` |
| `schriften.css` + `schriften/` | alle Schriften, lokal ausgeliefert — eigene Kopie, weil dieses Repo nicht auf die Wurzel des Mathe-Repos zugreifen kann. `schriften/` ist der gemeinsame Ordner, die Lizenz liegt je Schrift daneben. Vier Stylesheets binden daraus ein: `schriften.css` (Source Serif 4, Source Sans 3, JetBrains Mono: Startseite, `ueber/`, `pruefungen/index.html` und die drei Unterseiten, `projektwoche/`), `projektwoche/beispiele/schriften.css` (dazu Bricolage Grotesque, STIX Two Text, IBM Plex Sans und Mono), `advent/schriften.css` (Mountains of Christmas, Nunito, Caveat, Great Vibes) und `pruefungen/schriften.css` (Atkinson Hyperlegible, Bitter: Präsentationen) |
| `CNAME` | `begreifbar.ch` — eine Zeile, LF, kein BOM |
| `favicon.svg`, `favicon-32.png` | das Hauptzeichen (seit 01.01.2027): ein b, das wie eine Hand um eine Kugel greift, Blau = Mathematik, Bernstein = Physik. Die Marke heisst **begreifbar.ch**, immer mit Endung (Entscheid des Auftraggebers). Steht als Home-Knopf oben links auf jeder Seite. Überall mit `?v=2` eingebunden, damit Browser nach einer Änderung nicht das alte Bild zeigen: bei neuem Zeichen auf allen Seiten hochzählen |
| `zeichen/` | `bauen.py` zeichnet das Hauptzeichen, die Zeichen für den Browser-Tab (`<fach>/<form>.svg` und `-32.png`; Bild = Seitenart, Farbe = Fach) und `anleitung/treppe.svg`. SVG und PNG nie von Hand ändern, sondern `python3 zeichen/bauen.py --png`. Die Ordner `mathe/`, `physik/`, `sek1/`, `ea/` sind auch die Vorlage für die Lehrmittel, die sie in ihr Repo kopieren. `heim.css` gestaltet den Home-Knopf |
| `projektwoche/` | Projektwoche IDM 2027: Ergänzung zur Ausschreibung (Eckdaten, Lernziele, Eigenleistung, Lehrpersonen), Beispiele als Titelkacheln (einfachere lokal; anspruchsvollere: zuerst vier lokale — Schrägbild-Werkstatt, Transformationslabor, Zeitstrahl, Funktionsfinder —, dann fünf Seiten auf Physik und Mathe; alle im neuen Tab; darüber der Hinweis, dass das eigene Produkt nichts mit Mathe oder Physik zu tun haben muss und begreifbar.ch selbst ein grösseres Beispiel ist — eine Website mit mehr oder weniger Bewegung genügt) und Wegweiser |
| `projektwoche/beispiele/` | die drei einfacheren Beispiele (Lernkartei, Rechner, Spiel), aus `Beispielseite-Projektwoche-2027` übernommen; angepasst: Rücklink entfernt (sie öffnen im neuen Tab); im Spiel Handy-Raster, Emoji je Paar (Lernmodus, ausschaltbar für den Prüfmodus) und reine Worterklärungen. Dazu `schraegbild-werkstatt.html`, das erste der anspruchsvolleren Beispiele (Schrägbild und Dreitafelprojektion zeichnen, 3D-Modell, Netz, Details, Druck): Fassung des Auftraggebers vom 21.10.2026, unverändert übernommen, ohne externe Dateien. Ebenso vom Auftraggeber (21.10.2026): `transformationslabor.html` und `funktionsfinder.html` (Gerüst `<!doctype>`/`head`/`body` ergänzt, Google Fonts und MathJax-CDN durch `schriften.css` und `mathjax/tex-svg.js` ersetzt, MathJax 3.2.2 aus `tals-mathe/vendor` kopiert) sowie `zeitstrahl/` («Köpfe hinter dem Stoff», aus `~/Zeitstrahl.zip`; ebenso Gerüst und lokale Schriften, bei schmalem Bildschirm umbrechende Schalter). In `zeitstrahl/bilder/` 111 Bildnisse, deren Lizenz am 21.10.2026 bei Wikimedia geprüft wurde (gemeinfrei, CC0 oder ohne Einschränkung). Bewusst weggelassen, weil die Seite unter jedes Bild «gemeinfrei» schreibt: Young (CC BY-SA 4.0), Malthus und Varignon (CC BY 4.0), Ohm (Datei auf Commons nicht mehr auffindbar); dort zeigt die Seite die Silhouette. Wer sie aufnehmen will, braucht eine Namensnennung je Bild |
| `projektwoche/themen/` | die zwölf Kursthemen der Ausschreibung, nach Tagen geordnet und gewichtet |
| `projektwoche/werkstatt/` | Entstehung von begreifbar und Einsteiger-Anleitung (Weg A Claude-App, Weg B Ubuntu + Claude Code), mit `einrichten.sh` und `CLAUDE-vorlage.md` |
| `projektwoche/leiste.js` | mitlaufende Sprungleiste ab 1100 px für werkstatt/, themen/, kickoff/ — baut sich aus h2, Tagesköpfen und nummerierten `details` |
| `projektwoche/kickoff/` | Entwurf für den Kick-off im Januar 2027 — **bewusst nirgends verlinkt** und `noindex`, bis Daten, Altersfrage und Abo geklärt sind; Platzhalter ⟪…⟫ |
| `advent/` | Adventskalender der Klassen (seit 1.12.2026), erreichbar über «Aktuelles» auf der Startseite (Tannenbaum `.baum` vor dem Link). `advent/index.html` ist die weihnachtliche Auswahlseite: je Klasse eine Christbaumkugel, die den Kalender in einem eigenen Tab öffnet. Die sechs Kalender (`bm12025a`, `bm22026a` Physik; `bm22026c`, `ea2025`, `ea2026c`, `vk2026c` Mathe) stammen aus `~/advent.zip`, Fassung des Auftraggebers; angepasst: Google Fonts und MathJax-CDN durch `advent/schriften.css` (Mountains of Christmas, Nunito, Caveat, Great Vibes in `/schriften/`) und `../projektwoche/beispiele/mathjax/tex-svg.js` ersetzt, `noindex` und Favicon ergänzt, in `vk2026c` Türchen 22 ein `<` in der Lösung maskiert (`&lt;`, sonst verschluckt der Browser den Rest als Tag). Türchen öffnen nach Datum (Dezember, Tag ≤ heute), Lösung ab dem Folgetag; `#vorschau` zeigt alles, `#tag-12` spielt einen Tag vor. Der Stand liegt je Kalender in `localStorage` (`<klasse>-advent`) |
| `.nojekyll` | schaltet die Jekyll-Verarbeitung ab, wie im Mathe-Repo |

## Ändern

Direkt hier im Repo bearbeiten und committen. **Den Push macht der Auftraggeber**;
danach baut Pages aus `main` / Wurzel, nach ein bis zwei Minuten ist die Änderung live. Es gibt keine zweite
Kopie mehr; der frühere Ordner `apex-startseite/` im Mathe-Repo ist seit
08.10.2026 entfernt.

**Nach dem Push prüfen:** `curl -s https://begreifbar.ch/ | grep -c googleapis` muss `0`
ergeben, und im Netzwerk-Tab darf keine Anfrage an einen fremden Host stehen.

## Aufsetzen (erledigt, zur Dokumentation)

1. Repository anlegen, z. B. `go4exercises/begreifbar`, öffentlich.
2. `index.html`, `schriften.css`, `schriften/`, `CNAME`, `favicon.svg` und
   `.nojekyll` ins Wurzelverzeichnis legen — nicht in einen Unterordner, sonst
   liefert Pages 404.
3. Pushen.
4. **Settings → Pages**: Source auf `Deploy from a branch`, Branch `main`, Ordner `/ (root)`.
   Unter *Custom domain* sollte `begreifbar.ch` bereits aus der `CNAME`-Datei stehen.
5. Warten, bis GitHub das Zertifikat ausgestellt hat (bis zu 24 h), dann
   **Enforce HTTPS** anhaken.

Die DNS-Einträge: vier A- und vier AAAA-Records am Apex, `www` als CNAME. Gemessen am
31.8.2026: Zertifikat gültig, Enforce HTTPS aktiv, keine Warnung mehr.

### `www` mitnehmen

Ein Pages-Repo bedient entweder `begreifbar.ch` **oder** `www.begreifbar.ch`.
Trägt man den Apex als Custom domain ein, leitet GitHub `www` automatisch
dorthin um, sofern der CNAME-Eintrag steht — das ist hier der Fall. Nach dem
Aufsetzen einmal `curl -I https://www.begreifbar.ch/` prüfen.

## Was bewusst nicht drin ist

- **Kein `og:image`.** Ein Vorschaubild müsste diese Seite zeigen, nicht eines
  der Fächer; `og-bild.png` aus dem Mathe-Repo trägt «Mathe begreifbar»
  und wäre hier falsch. Link-Vorschauen zeigen vorerst nur Titel und Text. Wenn
  du eines willst: `.claude/tools/build-bilder.mjs` im Mathe-Repo ist die
  Vorlage, dort ist der Aufbau in ~40 Zeilen HTML beschrieben.
- **Kein eigenes Impressum.** Fusszeile und Rechtliches verweisen auf
  `mathe.begreifbar.ch`, damit der Text nur an einer Stelle gepflegt wird und
  nicht auseinanderläuft. Wenn der Apex später eigenständig wirken soll, gehört
  eine eigene `rechtliches.html` dazu.

## Ein Fach dazunehmen

`scripts/neue-subdomain.py` im Mathe-Repo macht den ganzen Weg von der ZIP-Datei
bis zur fertigen Kachel:

```bash
python3 scripts/neue-subdomain.py chemie ~/Downloads/chemie.zip \
    --titel Chemie --marke Grundlagenfach --farbe gruen \
    --text "Stoffe, Reaktionen und Stöchiometrie — mit Rechenweg."
```

Es packt das ZIP aus, legt `CNAME` und `.nojekyll` an, wartet auf den
DNS-Eintrag, erstellt das Repository, schaltet Pages ein, erzwingt HTTPS, klont
dieses Repo, hängt die Kachel ein und pusht. Mit `--nur-pruefen` läuft alles bis
zum Auspacken, ohne etwas anzulegen.

Eine **einzelne Seite** geht genauso — dann ohne Kachel, weil sie nicht ins
Fächer-Verzeichnis gehört:

```bash
python3 scripts/neue-subdomain.py sonnenfinsternis ~/sonnenfinsternis.html --ohne-kachel
```

Die Datei wird zu `index.html`; verweist sie auf Bilder oder CSS daneben, meldet
das Skript die Fundstellen — dann entweder alles einbetten oder ein ZIP übergeben.

Die Kacheln stehen zwischen `<!-- FAECHER:ANFANG -->` und `<!-- FAECHER:ENDE -->`,
die Fachfarben zwischen `<!-- FACHFARBEN:ANFANG -->` und `<!-- FACHFARBEN:ENDE -->` —
das Skript schreibt genau dorthin. Von Hand geht es genauso: eine Kachel kopieren,
Klasse `f-<fach>` vergeben und eine Farbzeile ergänzen.

**Stand 24.12.2026:** Alle vier Kacheln stehen zwischen den `FAECHER`-Marken und sind
gleich gebaut: Titel als Link über die ganze Kachel (`.f-haupt`), eine Zeile Text
(`.f-text`). Bei Mathematik und Physik kommt `.wege` dazu — Kompetenzmatrix, Präsentationen, Themenseiten,
Leitprogramme, Clips, Lernpfade, Werkzeuge, Simulationen als Textlinks, **nur beim Überfahren oder mit
der Tastatur sichtbar**; ohne Maus (Touch) entfallen sie. Kommt im Fach-Repo ein Angebot
dazu, dort einen `.weg` ergänzen und die Lernform in `anleitung/` erklären.

**Achtung Skript:** `scripts/neue-subdomain.py` hängt noch die Kachel im alten Aufbau
ein (`.f-marke`, Knöpfe, `.f-adresse`) — diese Klassen gibt es hier nicht mehr. Nach
einem Skriptlauf die neue Kachel von Hand an eine bestehende angleichen, oder das
Skript im Mathe-Repo nachziehen.

Die Seite hat kaum Prosa; Stufen und Fächer nennen nur noch Seitentitel, Beschreibung
(`description`, `og:description`) und die Kacheln selbst.

## Neue Seite: Tab-Zeichen und Home-Knopf

Jede Seite bekommt im `<head>` das Zeichen ihrer Art und `heim.css`, dazu oben links den Home-Knopf
(Pfade je nach Ordnertiefe). Alles unter `pruefungen/` trägt `pruefung` in der Fachfarbe, `advent/` den Baum,
`projektwoche/` die Glühbirne, Startseite, `anleitung/` und `ueber/` das Hauptzeichen.

```html
<link rel="icon" href="../../zeichen/mathe/pruefung.svg" type="image/svg+xml">
<link rel="icon" href="../../zeichen/mathe/pruefung-32.png" sizes="32x32" type="image/png">
<link rel="stylesheet" href="../../zeichen/heim.css">

<a class="heim" href="../../" aria-label="begreifbar.ch, Startseite" title="begreifbar.ch"><img src="../../favicon.svg?v=2" alt="" width="40" height="40"></a>
```

In den Präsentationen steht der Knopf als Erstes in `#top`, bei zentriertem Kopf mit `class="heim ecke"`, auf dunklem Grund zusätzlich `hell`.
Auch die gelieferten Seiten (Beispiele der Projektwoche, Adventskalender) haben ihn; bei einer neuen Lieferung
wieder einsetzen. Kontrolle, muss leer sein: `git ls-files '*.html' | xargs grep -L 'class="heim'`

## Pflege

Die Startseite nennt die Fächer, aber keine Kapitel — sie muss also nicht
mitwachsen, wenn in Mathe oder Physik Teilgebiete dazukommen. Zu ändern ist sie
nur, wenn ein Fach dazukommt, eine Adresse wechselt oder die Fachbeschreibung
nicht mehr stimmt.

**Matura und Passerelle:** Kommt eine Session dazu, braucht es die Präsentation ohne Originaltext
(Zeile «Urheberrecht Prüfungen») und eine Tabellenzeile auf der Unterseite (`mathe-matura/index.html`
usw.; Zeitspanne auch im Abschnitt von `pruefungen/index.html` nachführen). Kontrolle, beide Zahlen
müssen gleich sein:

```bash
grep -ho '<div class="orig"' pruefungen/{mathe-matura,mathe-passerelle,physik-matura}/20*.html | wc -l
grep -ho 'in der Originalprüfung\.</p></div>' pruefungen/{mathe-matura,mathe-passerelle,physik-matura}/20*.html | wc -l
```

**Aufnahmeprüfung BM:** gezeigt werden je Kanton die letzten vier Jahrgänge. Kommt einer dazu (Frühling),
Präsentation und PDF ablegen, Zelle in `pruefungen/index.html` ergänzen und den ältesten Jahrgang entfernen.

Die Links auf die Herausgeber der Aufnahmeprüfungen und auf das SBFI zeigen auf fremde Seiten,
die jährlich umgebaut werden können. Prüfen (überall `200`; ob die Prüfung dort noch steht,
zeigt nur ein Blick auf die Seite):

```bash
grep -oh 'href="https://[^"]*"' pruefungen/index.html pruefungen/*/index.html pruefungen/mathe-aufnahme/*.html |
  cut -d'"' -f2 | sort -u |
  xargs -n1 curl -s -o /dev/null -A Mozilla/5.0 -w '%{http_code} %{url_effective}\n'
```

**Anleitung:** `anleitung/` verlinkt auf die Übersichten in Mathe und Physik. Wird dort eine Datei umbenannt, bricht der Link hier. Prüfen (überall `200`):

```bash
grep -oh 'https://[a-z0-9-]*\.begreifbar\.ch/[^"]*' anleitung/index.html | cut -d'#' -f1 | sort -u |
  xargs -n1 curl -s -o /dev/null -w '%{http_code} %{url_effective}\n'
```

**Projektwoche:** Von den «anspruchsvolleren» Beispielen liegt die Schrägbild-Werkstatt hier
im Repo; die übrigen zeigen auf fünf Seiten in Mathe und Physik (Bungee-Sprung, Fall und
Wurf, Leitprogramm Quadratische Funktionen, Wellenexperimente, Praxisbeispiel BM2-Klasse).
Wird dort eine Datei umbenannt, bricht der Link hier. Prüfen:

```bash
grep -o 'https://[a-z]*\.begreifbar\.ch/[^"]*' projektwoche/index.html |
  xargs -n1 curl -s -o /dev/null -w '%{http_code} %{url_effective}\n'
```

Namen: Autor und © «Raphael Arnold Kohler», Lehrpersonen an der IDM «Raffael Kohler und
Fiona Bär», Kontakt «via Teams, Raffael Arnold» — die Unterschiede sind gewollt.
