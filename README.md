# Falkenau

Zuerst lesen: `FORTSCHRITT.md` (Stand und Entscheidungen), dann `UMFANG.md` (alle Mechaniken).

## Neues Spiel

- `proben/stilblatt.html`: Stilblatt zum Antippen, im Browser öffnen
- `spiel/stil`: Zeichenkasten, Gebäude, Waren, Zierrat und zusammengesetzte Figuren
- `spiel/schrift`: Schrift Alegreya samt Lizenz
- `spiel/pruefung/fenster.js`: prüft alle Fenster in allen iPhone-Größen
- `werkzeug/stilblatt`: `figuren.js` setzt die Figuren zusammen, `bau.js` baut die Seite

Neu bauen: `node werkzeug/stilblatt/figuren.js && node werkzeug/stilblatt/bau.js && node spiel/pruefung/fenster.js`

## Bilder

- `bilder/truppen/neutral`: 15 Truppen ohne Wappen, je drei Rüstungsstufen
- `bilder/truppen/umfaerbbar`: dieselben Bilder mit Platzhaltern. `F1` = Hauptfarbe, `F2` = zweite Schildfarbe
- `bilder/stil`: Vorlagen und Stilprobe
- `bilder/uebersicht`: alles auf einen Blick
- `werkzeug/nachzeichnen.py`: erzeugt die umfärbbaren Bilder aus der Vorlage
- `proben/schwertkaempfer.html`: Schwertkämpfer Stufe 1 als Gliederpuppe, im Browser öffnen
- `bilder/puppen/schwert1`: seine Einzelteile (beide Beine nutzen dieselben Bilder), `F1` in der Schärpe = Herrscherfarbe
- `werkzeug/puppe`: zerlegt die Vorlage und baut die Bewegungsseite
- `proben/ruestkammer.html`: ein Körper, alle Rüstungsteile und fünf Waffen einzeln wechselbar, im Browser öffnen
- `bilder/puppen/teile`: die Einzelteile dazu mit Gelenkpunkten
- `werkzeug/ruestkammer`: erzeugt Teile und Seite

## Aktueller Stil: flacher Vektorstil

Saubere Flächen, dicke dunkle Außenlinie, dünne Innenlinien, gedeckte echte Metall-, Leder- und Stofffarben. Er ersetzt den Holzschnitt.

- `bilder/puppen/flach`: alle Teile (`_rand` = Außenlinie, `F1` = Herrscherfarbe), Gelenke in `b.json`
- `bilder/uebersicht/heer_fuss.png`, `heer_ritt.png`: alle Krieger zu Fuß und zu Pferd
- `werkzeug/flacher_stil`: `pferd_teile.py` zeichnet alle Teile samt Pferd, `pferd_seite.py` und `pferd_back.js` bauen die Seite

## Früherer Stil: kolorierter Holzschnitt

Kräftige, leicht unregelmäßige dunkelbraune Tuschekontur, innen feinere Linien. Gedeckte Erdfarben: Ziegelrot, Ocker, Lederbraun, Eisengrau. Zwei bis drei harte Schattenstufen, Licht von links oben, kurze Schraffuren, leicht fleckige Farbe wie auf altem Pergament. Stämmige Proportionen, klare Silhouette, wenige typische Details. Keine weichen Verläufe, kein Hochglanz, keine Fotos, keine Pixelgrafik.

## Noch offen

- Farbige Armbinde oder Schärpe für `schwert1`, `bogen3`, `speer3`, `armbrust1`, `armbrust3` (noch ohne Herrscherfarbe)
- Reiter auf den Pferden
- Kleine helle Lücken nacharbeiten, Bilder fürs iPhone verkleinern

## Testschlacht

- `proben/testschlacht.html`: spielbare Schlacht mit vier Zoomstufen, sieben Taktiken nach echten Schlachten und eigenen Taktiken
- `werkzeug/schlacht/kampf.js`: die Kampfregeln, ohne Bild. Alle Werte sind Startwerte
- `werkzeug/schlacht/probe.js`: lässt jede Taktik gegen jede kämpfen
- `werkzeug/schlacht/spieler.js`: prüft, was der Zeitpunkt des Zeichens ausmacht
