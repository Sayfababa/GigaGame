# Umfang von „Falkenau fürs iPhone“

Jede Mechanik, ihre Lösung ohne begehbare Karte, ihre Etappe und ihr Stand.

**Grundlage ist bisher nur der Bauauftrag.** Das PC-Spiel lag nicht vor. Diese Liste ist deshalb nicht gegen `SPIELKONZEPT.md` geprüft, dort können weitere Mechaniken stehen.

So ist die Spalte „Fehlt“ zu lesen:
- **Name einer Datei oder Tabelle**: Werte oder Regeln stehen nur im PC-Spiel. Sie werden nicht erfunden.
- **–**: Der Auftrag reicht zum Bauen.
- „Startwert“ in der Lösung heißt: neu für diese Fassung, darf nach Messung angepasst werden.

**Stand:** Alles ist offen, außer es steht ausdrücklich „fertig“ dabei. Bisher ist noch keine Spielregel gebaut.

## 1. Ketten, die als Test ablaufen müssen

| Nr. | Kette | Etappe |
|---|---|---|
| 1 | Holzfäller werden Soldaten → Winterholz fehlt → Kälte → Beliebtheit sinkt → Wegzug → weniger Steuern → Sold fehlt → schwächerer Kampf | 1 beginnt, 3 ganz |
| 2 | Volle Lager → größere Raubzüge → mehr Wachen → mehr Sold → höhere Steuern → Unmut | 3 |
| 3 | Handel mit Eberstein → Kaufungen grollt → Spannung → Ultimatum → Krieg oder Nachgeben | 5 |
| 4 | Heer in der Ferne → Fürst bemerkt das leere Dorf → Angriff | 5 |
| 5 | Eroberung → Angst der anderen Fürsten → Bund gegen mich | 6 |
| 6 | Nahe Vorkommen gehen aus → weitere Wege → Außenposten → Karren → Räuber → Begleitschutz | 7 |

Jede Entscheidung hat eine echte Wahl, einen Preis, eine sofortige und eine spätere Folge, Wirkung auf mindestens zwei andere Bereiche und eine sichtbare Begründung.

## 2. Zeit

| Mechanik | Lösung | Etappe | Fehlt |
|---|---|---|---|
| Jahreszeiten | 10 Minuten je Jahreszeit, Jahr 40 Minuten, Start im Frühling | 1 | – |
| Wetter | wechselt höchstens alle 2 Minuten | 1 | Arten und Wirkung (`season.ts`) |
| Tempo | Pause, 1×, 2×, 3×. In der Pause alles ansehen und befehlen | 1 | – |
| Hintergrund | Spiel steht still, beim Zurückkommen pausiert | 1 | – |
| Tempo bei Gefahr | Angriff oder Kriegserklärung stellt auf 1× | 3 | – |
| Ruhe | eine große Entscheidung zugleich, danach 3 Minuten Pause, höchstens zwei je Jahreszeit. Dringende Drohungen ausgenommen, im Kampf keine | 2 | – |
| Bedenkzeit | läuft bei jedem Tempo gleich schnell, auf Reisen keine Frist | 2 | Länge der Fristen |
| Einstellungen | anhalten bei Entscheidung, bei Gefahr, beim Lesen | 2 | – |

## 3. Ersatz für die Karte

| Mechanik | Lösung | Etappe | Fehlt |
|---|---|---|---|
| Entfernung | Zahl in Schritten. Ertrag je Arbeiter und Minute = 60 × Last ÷ (Last × Sekunden + 2 × Entfernung ÷ Tempo). Last 10, 11, 12. Tempo 2,4. Nahrung 0,7, Holz 0,8, Stein 1,1, Gold 2,5 Sekunden | 1 | Faktoren für Werkzeug, Lagerstufe, Stimmung (`balance.ts`) |
| Straßen | „Straße zu diesem Ort“. Feldweg 15 %, Pflaster 30 % schneller, auch für Feinde | 2 | Preis je Schritt |
| Umland | gemalte Orte mit Bild, Entfernung, Vorrat, Arbeitern, Gefahr. Beeren und Weizen 4, Wald 8, Stein 17, Gold 27 (Startwerte) | 1 | Vorratsmengen (`veins.ts`, `ROCKS`) |
| Wald | nahe, mittlere, ferne Bäume. Försterei pflanzt nach | 1, Försterei 2 | Mengen, Wachstum |
| Beeren | tragen nach 6 Minuten wieder | 1 | Menge |
| Adern | endlich, Vorrat sichtbar, neue Adern | 2 | `veins.ts` |
| Betriebe am Ort | Holzfällerlager, Steinbruch, Jägerhütte, Anglerhaus, Försterei verkürzen den Weg auf 2 | 1 einfach, 2 alle | Kosten (`BUILDING_INFO`) |
| Außenposten | ab Entfernung 30, stapelt 150 / 250 / 400, Turm und Wache | 7 | Kosten |
| Späher | bis zu drei Leute, acht Richtungen, nah oder weit, mit Pferden schneller | 2 | Dauer (`scout.ts`) |
| Funde | zwei Wege je Fund, Fundgeschichten | 2 | `scout.ts` |
| Späher melden Heere, finden Schwachstellen | Unbekanntes ist als unbekannt sichtbar | 4, 6 | – |
| Karren | Ware, Ziel, Balken, Restzeit. Risiko ruhig, unsicher, gefährlich. Fahren bei großer Gefahr nicht los | 5 | Last, Dauer, Überfallregeln |

## 4. Dorf

| Mechanik | Lösung | Etappe | Fehlt |
|---|---|---|---|
| Viertel | sechs, je 2 × 4 Plätze. Weitere bei 12, 25, 40, 55, 75 Einwohnern (Startwerte) | 1 eines, 2 alle | – |
| Bauplätze | klein ein Platz, groß zwei nebeneinander, Großbauten drei eigene am Rathaus | 1 | welche Gebäude groß sind |
| Nachbarn | Brunnen, Garten, Denkmal heben die Wohnlage. Schmiede, Kaserne, Pferdezucht, Weide machen Lärm. Freier Platz hinter dem Haus: Hof 10 % schneller | 2 | Höhe der Wirkung |
| Wirkung im Viertel | Mühle, Bäckerei, Badehaus, Schmiede | 2 | Höhe der Wirkung |
| Markt und Kirche | Stufe 1 eigenes Viertel, 2 angrenzende, 3 alle | 2 | – |
| Stadtviertel | sechs Arten, Rang I bis III. Beim Handwerkerviertel zählt das Umland mit | 2 | `city.ts` |
| Bauvorschau | Wohnlage vorher und nachher, Nachbarn, Fortschritt des Viertels. Zweiter Tipp baut | 1 einfach, 2 ganz | – |
| Umziehen, Abreißen | Umziehen kostet, Abreißen gibt die Hälfte zurück | 2 | Preis für Umzug |
| Gebäude | alles von Anfang an baubar, nur Kosten und einfache Voraussetzungen | 1 bis 7 | **vollständige Liste**, Kosten, Stufen, Unterhalt, Voraussetzungen, Aufschlag (`BUILDING_INFO`, `IMPROVE_COST`, fertig gerechnet nach `world.ts`) |
| Bekannte Preise | Wohnhaus 40 Holz, 32 s. Kaserne 145 Holz, 70 Stein, 136 s. Kathedrale 450 Holz, 630 Stein, 540 Gold, 416 s | – | – |
| Bauleute | mehr bauen schneller, Freie helfen und gehen zurück | 1 | Beschleunigung |
| Häuser | Garten, Hühnerstall oder Werkstatt. Bedarf für die nächste Stufe als Bildreihe | 2 | Werte, Bedarf |
| Schmiede | Waffen, Rüstung, Werkzeug, je drei Stufen | 2 Werkzeug, 3 ganz | Kosten, Wirkung |
| Handwerker gegen Gold | sofort fertig, bei Wiederholung teurer, nie bei Gefahr | 2 | Preis |
| Schmuck | kleine Ecke je Platz, verschiedene Stücke zählen, gleiche nicht | 2 | Stücke, Wirkung |
| Leute | Start fünf Leute, 100 Nahrung, fünf bleiben immer. Name und Können | 1 | Namensliste |
| Einteilen | − und +, langes Drücken setzt mehrere. Ertrag und Änderung an anderer Stelle sofort sichtbar. Erst Freie, sonst Frage woher | 1 | – |
| Können | Geselle, Meister. Neben Meistern lernt man schneller. Meister werden zuletzt Soldat | 1 | Lernzeiten |
| „Freie packen an“ | abschaltbar, am Anfang aus | 1 | – |
| Vorräte | vier Rohstoffe, volle Lager stoppen die Arbeit, Pfeil für mehr oder weniger, Haushalt mit „wann leer“ | 1 | Lagergrößen, Startvorrat außer Nahrung |
| Beliebtheit | 0 bis 100, geht langsam zum Ziel: 50 plus alle Gründe | 1 | `moodReasons`, Tempo |
| Steuern | 0 / 1 / 2 / 3 Gold je Kopf und Minute, Stimmung +10 / 0 / −10 / −20 | 1 | – |
| Essen | 0 / 2 / 4 / 6 Nahrung, Stimmung −25 / −10 / 0 / +10 | 1 | – |
| Weitere Gründe | Sorten, Schenke, Kirche, Markt, Wohnlage, Ansprüche der großen Stadt, vier Feste, Badehaus | 2 | Werte |
| Zuzug und Wegzug | über 50 zu, darunter weg. Fenster sagt wann oder was fehlt | 1 | Abstände |
| Not | langsamer, krank, Tote. Streik unter 15, Aufstand bei 0. Angekündigt, mit Weg zurück | 1 Hunger, 2 ganz | `HUNGER`, `DEATHS` |
| Winter | Warnung 4 Minuten im ersten Jahr, dann 2. Karte ab Sommer. 1,6 Holz je Kopf und Minute, im ersten × 1,35. Sammeln 76 %, im ersten 68 %. Felder halb, Beeren und Wild ruhen | 1 | – |
| Kälte | Beliebtheit −15, nach einer Minute arbeiten die meisten langsamer, niemand erfriert | 1 | wie viele, wie viel langsamer |
| Ernten | Erbsen, Möhren, Kürbisse, Kohl | 1 | `CROP_INFO`, `season.ts` |

## 5. Burg

| Mechanik | Lösung | Etappe | Fehlt |
|---|---|---|---|
| Vier Seiten | je 15 Längen (Startwert), ein Tor, zwei Türme, ein Graben. Eine Seite am Fluss, dort nur mit Floß | 4 | – |
| Mauerstufen | Palisade 6 Holz, Steinmauer 8 Stein, verstärkt 4 Holz und 16 Stein. Haltbarkeit 200 / 700 / 1300 | 4 | Bauzeit |
| Tor und Ring | ein Tor ist Pflicht. Bonus erst, wenn alle Seiten zu sind | 4 | Höhe des Bonus |
| Türme | schießen, Ausschau, Alarm | 4 | Kosten, Schaden |
| Ausfalltor, Pechgraben, Pfähle, Zugbrücke | als Ausbau je Seite | 4 | Kosten, Wirkung |
| Besatzung | Soldaten je Seite, oben härter und geschützt. Reserve braucht 8 Sekunden (Startwert) | 4 | Bonus |
| Schäden | bleiben, werden geflickt, unter Beschuss ruht die Arbeit | 4 | Kosten, Dauer |
| Alarmglocke | alle ins Rathaus, Arbeit steht, sie schießen von dort | 4 | Schaden |

## 6. Heer

| Mechanik | Lösung | Etappe | Fehlt |
|---|---|---|---|
| Soldaten | sind vorher Dorfbewohner, essen, wohnen, bekommen Sold: 1 Gold, ab dem 11., 21., 31. Mann je eins mehr, Kommandanten 3. Ohne Sold ein Viertel schwächer | 3 | – |
| Truppen | Speer, Bogen, Schwert, Armbrust, Reiter, Ritter, Bogen und Armbrust zu Pferd | 3 | `UNIT_INFO`, `COUNTERS` |
| Hellebarde, Räuber, Söldner | **Bilder vorhanden, Rolle offen**: Hellebarde steht nicht in der Truppenliste | 3 | Entscheidung |
| Kommandanten | Paladin (Schild), Waldläuferin (Pfeilhagel), Kriegsfürstin (Sturmangriff), Priesterin (Segen). Höchstens drei zugleich, 120 / 220 / 350 Gold und ein Pferd. Fünf Stufen, Talente auf 3 und 5 | 3 | Werte, Talente, Dauer der Fähigkeiten |
| Dorfwache, freies Heer | 5 Mann, 12 Mann mit vier Aufträgen | 3 | welche Aufträge |
| Haltung, Aufstellung | angreifen, halten, lauern, ausweichen. Linie, Keil | 3 | Faktoren |
| Verbundene Heere | Mitte, zwei Flanken, hinten, Reserve. Zange, Schildwall, Sturm, Falle | 3 | Faktoren |
| Veteranen, Übungsplatz, Spital, Söldner | wie im PC-Spiel | 3 | Werte |
| Gefangene | vier Entscheidungen | 3 | welche vier |
| Belagerungsmaschinen | als Truppe im Feldzug | 6 | Werte |
| Aufträge | Dorf schützen, Seite besetzen, Karren begleiten, Streife, Ort bewachen, Lager angreifen, Feldzug, Expedition. Mit Dauer, Kosten und Rest daheim | 3 bis 7 | – |

## 7. Schlacht

| Mechanik | Lösung | Etappe | Fehlt |
|---|---|---|---|
| **Grundform** | Auftrag: drei Abschnitte und Reserve. Es gibt außerdem die Testschlacht mit Positionen und sieben Taktiken | 3 | **Entscheidung nötig: ersetzen oder ergänzen?** |
| Aufstellen | vor dem Kampf verteilen, Aufklärung zeigt mehr vom Feind | 3 | – |
| Gelände, Wetter | Feld, Wald, Brücke, Furt, Hügel | 3 | Faktoren |
| Phasen | Anmarsch, Zusammenstoß, Ringen, Entscheidung. Jede Sekunde neu gerechnet | 3 | – |
| Breite | höchstens acht vorn, auf Brücke und Furt vier (Startwerte) | 3 | – |
| Schaden | Leben, Schaden, Schlagtempo mal Konter, Rang, Kommandant, Waffen, Haltung, Aufstellung, Gelände, Wetter | 3 | `UNIT_INFO`, `COUNTERS` |
| Flanke | +20 %, Rücken +40 % und Schrecken | 3 | – |
| Moral | Feinde können fliehen, mein Heer nie von selbst | 3 | Schwellen |
| Befehle | halten, angreifen, Reserve, Fähigkeit, Flankenzeichen, Verlegen (6 Sekunden, Startwert), Rückzug | 3 | – |
| Anzeige | drei Spalten, Balken und Lage je Abschnitt, ein wichtiger Satz, Aussicht in fünf Stufen, drei Gründe danach | 3 | – |
| Verluste | echte Leute. Wer das Feld behält, rettet etwa die Hälfte | 3 | – |
| Dauer | klein 30 bis 60, groß 90 bis 180 Sekunden | 3 | – |
| Prüfziele | je 200 Kämpfe: gleich gegen gleich 45 bis 55 %. Konter mindestens 65 %. Gute Befehle gegen +20 % mindestens 50 %, ohne höchstens 25 %. Doppelte Stärke fast nie. 12 haltende Speere schlagen 12 Ritter | 3 | `counters.test.ts`, `taktik.test.ts` |

## 8. Belagerung und Räuber

| Mechanik | Lösung | Etappe | Fehlt |
|---|---|---|---|
| Ich werde belagert | Sammeln, Plan (Sturm, Zange, Beschuss), schwächste Seite, Bliden, Graben, Leitern oder Rammbock, Bresche, Hof. Zweiter Versuch nach Pause | 4 | `HOST`, `HIRE`, `FIRST_SIEGE` |
| Vorlieben | Eberstein Zange, Kaufungen Beschuss, Marienfeld im Wechsel. Erste Belagerung immer einfacher Sturm | 4 | – |
| Antworten | Wachen verlegen, Leitern umstoßen, Pech, Ausfall, flicken, Reserve | 4 | Wirkung |
| Niederlage | beendet nie das Spiel. Danach eine Jahreszeit Schonung und Hilfe | 4 | `SACK`, `MERCY` |
| Ich belagere | Überfall, Sturm, Aushungern als sichtbare Phasen. Außentor, Vorhof, Kernburg. Schwachstelle durch Spione und Späher | 6 | `RING`, Wachen |
| Burgen der Fürsten | Bollwerk, Wasserburg, Stadtmauer mit drei Toren | 6 | `WARD_STYLE` |
| Urteil | verschonen, plündern, Vasall, übernehmen | 6 | Folgen |
| Eroberte Städte | Treue, Abgaben, Besatzung, Aufgabe, eigenes Können | 6 | Werte |
| Räuberlager | Wachen, Beute, Gefangene. Zerstören bringt Beute und Ruhe | 3 | Werte |
| Raubzüge | wachsen mit Reichtum, ohne Gegenwehr dreister | 3 | Formel |
| Schutzgeld, Lösegeld, Entführung, Hinterhalt | als Entscheidungskarten | 3, Hinterhalt 5 | Summen |
| Nester und Räuberkönig | auf der Weltkarte | 7 | `atlas.ts` |

## 9. Fürsten

| Mechanik | Lösung | Etappe | Fehlt |
|---|---|---|---|
| Drei Fürsten | Eber (Eberstein), Äbtissin (Marienfeld), Kaufmann (Kaufungen) mit Wesen, Waren und Sprache aus dem Auftrag | 5 | Porträts |
| Werte | Ansehen −100 bis 100, Spannung 0 bis 100 (höchstens 10 je Minute), Stärke, Kriegsmüdigkeit | 5 | Gründe und Höhe |
| Ultimatum | ab 40 gereizt, ab 70 Ultimatum. Kann bluffen, Spione erkennen es | 5 | Regeln |
| Verhandeln | jeder Summand und der Fehlbetrag sichtbar | 5 | Bewertung |
| Verträge | Handel, Nichtangriff, Bündnis, Frieden, Lieferung, Alleinrecht, Schutzbrief. Ruf, Kündigung, Wortbruch | 5 | Fristen, Strafen |
| Gunst, Geschenke, Bankett, Reichstag, Forderungen, Kriegsgrund | als Handlungen je Fürst | 5 | Werte |
| Spione | erkennen Bluff, Heer und Schwachstelle | 5, 6 | Regeln |
| Eigenes Handeln | bauen, handeln, streiten, Vormacht, Gebiete, meine Schwäche nutzen, Bund gegen mich. Ohne Schummeln | 5, 7 | `feud.ts`, `realm.ts`, `WITS` |

## 10. Handel

| Mechanik | Lösung | Etappe | Fehlt |
|---|---|---|---|
| Geschäfte | je Stadt ein Verkauf und ein Einkauf. Grundlage 25 Waren zu 20 Gold | 5 | – |
| Preise | zusammen 70 bis 150 %. Viel Handel drückt, erholt sich. Kein Gewinn durch Hin und Her | 5 | `CITY_PRICE`, Erholung |
| Zölle | 0 / 6 / 14 / 28 Gold je Karren, Ansehen 0 / −5 / −15 / −30 | 5 | – |
| Engpass, Bestellung, Großauftrag, eigene Karren, Fernkaufmann | als Zeilen und Karten | 5 | Mengen, Fristen, seltene Waren |

## 11. Reich

| Mechanik | Lösung | Etappe | Fehlt |
|---|---|---|---|
| Weltkarte | 13 gemalte Regionen als Netz | 7 | `atlas.ts` |
| Expeditionen, Begegnungen, Siedlungen, Not in der Ferne | je ein gewagter, ein vorsichtiger und ein eigener Weg des Kommandanten | 7 | `atlas.ts`, Texte |
| Kleine Dörfer | Vertrauen, Größe, Bedarf, Schutz, Miliz, Ausrauben | 7 | Werte |
| Gebiete | Turm, Einnahmen, Schatz, Verteidigung | 7 | Werte |
| Großbauten | Kathedrale, Zitadelle, Zunfthaus in drei Abschnitten mit Baumeister | 7 | Zitadelle, Zunfthaus, Baumeister |
| Stadtziele | eines immer sichtbar, mit Belohnung, ohne Frist | 1 erste, 2 alle | `goals.ts` |
| Siegwege | Eroberung, Kathedrale, Wohlstand, Bündnis. Danach weiterspielen | 7 | genaue Bedingungen |

## 12. Buch

| Mechanik | Lösung | Etappe | Fehlt |
|---|---|---|---|
| Kapitel | Entscheidungen, Fürsten, Krieg, Volk, Handel, Reich, Chronik. Siegel zählt Offenes. Leere Kapitel sind bis zu ihrer Etappe nicht zu sehen | 2 bis 7 | – |
| Entscheidungskarten | zwei oder drei Antworten mit Folge und Aussicht | 1 | `decisionText.ts` |
| Berichte, Jahresrückblick | nur echte Änderungen, Alltägliches zusammengefasst | 2 | `chronicleText.ts` |

## 13. Stil

| Mechanik | Lösung | Etappe | Stand |
|---|---|---|---|
| Zeichenart | flacher Vektorstil statt Tuschezeichnung, so entschieden | 0 | Stilblatt gebaut, wartet auf dein Ja |
| Figuren | ein Körper mit Gelenken, wechselbare Teile, Farbe des Herrschers zuweisbar | 0 | 19 zu Fuß, 5 zu Pferd, dazu Paladin und Holzfäller |
| Paladin | Weiß, rotes Kreuz, Strahlenkranz. Gesicht ist **neu entworfen**, die Vorlage fehlte | 0 | wartet auf dein Ja |
| Übrige Kommandantinnen und Fürsten | Farben und Zeichen aus dem Auftrag | 3, 5 | offen, Porträts des PC-Spiels fehlen |
| Gebäude | aus Code, mit Schnee und Herrscherfarbe | 0 bis 7 | drei fertig gezeichnet |
| Waren und Zeichen | vier Waren, dazu Beliebtheit und Einwohner | 0 | gezeichnet |
| Lebendiges Dorf | Ausbaustufen, Baustellen, Jahreszeit, Rauch, Schäden, Feuer, Feste | 1 bis 4 | Schnee und Rauch gezeichnet |

## 14 und 15. Bildschirm und Fenster

| Mechanik | Lösung | Etappe | Stand |
|---|---|---|---|
| Aufbau | Leiste, Hinweiszeile, Bühne, Karten, fünf Seiten | 1 | offen |
| Hochformat | im Querformat gemalter Hinweis, das Spiel pausiert | 1 | Hinweis im Stilblatt fertig |
| Einstieg | über Stadtziele, ein Satz je Neuheit | 1 | offen |
| Zweiter Tipp | bei Krieg, Abriss, Vertragsbruch, aussichtsloser Schlacht | 2 | offen |
| Drei Fensterformate | großes Blatt 361×540, Entscheidungskarte 361×480, Meldung 361×64 | 0 | gebaut, wartet auf dein Ja |
| Höchstlängen | je Textplatz festgelegt, zu viel Text kommt auf die nächste Seite | 0 | gebaut |
| Automatische Prüfung | `spiel/pruefung/fenster.js`, alle Größen, Startbildschirm und Safari | 0 | läuft fürs Stilblatt |

## 16. iPhone

| Mechanik | Lösung | Etappe |
|---|---|---|
| Sichere Ränder | Abstände kommen vom Gerät | 0, gebaut |
| Startbildschirm, Symbol, ohne Internet | sobald es unter einer sicheren Adresse liegt | 1 |
| Speichern | alle 10 Sekunden, nach Entscheidungen, beim Verlassen. Zweiter Stand, Datei sichern und laden, Versionsnummer | 1 |
| Größe | erster Start unter 5 MB | 1 |
| Kein Zoomen, Markieren, Verschieben | – | 0, gebaut |
| Ton | erst nach dem ersten Tipp, abschaltbar | 8 |
| Zufall mit Startzahl | jede Partie wiederholbar | 1 |

## 17. Bewusst nicht dabei

Zeitalter, Fruchtfolge, dauerhafte Erlasse, Spielplatz, Zeughaus, Ölkessel am Tor, automatische Flucht meines Heeres, lange Warenketten, Käufe, Werbung, Wartezeiten zum Freikaufen. Grund: so im Auftrag festgelegt.

Durch die fehlende Karte entfallen Felder, Wegsuche, Positionen im Dorf und das Laufen auf der Karte. Ersatz ist die Entfernung als Zahl.

## 18. Balance

Automatische Testspieler (Händler, Krieger, Baumeister, Diplomat, Untätiger), je 20 Partien über zwei Stunden. Richtwert: nach 45 Minuten rund 80 Einwohner. Mindestens eine sinnvolle Entscheidung je Minute. Teilprüfung ab Etappe 1, vollständig in Etappe 8.
