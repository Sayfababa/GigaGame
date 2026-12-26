# Aussehen und Leben

- `skin.py` baut aus `ui_basis.html`, `haut.css`, `feld.js` und `klang.js` die fertige `ui.html`. Danach `bau.py` ausführen. Alle Dateien müssen dafür in einem Ordner liegen.
- `feld.js`: bewegtes Schlachtfeld, Kartenreihen, Rückmeldungen
- `fenster.css`, `w_*.webp`: gemalte Fenster, Knöpfe und Leisten, geschnitten mit `fenster_schneiden.py`
- `s_*.webp`: gemalte Symbole, geschnitten mit `symbole_schneiden.py`
- `seiten.js`: übersichtliche Seiten (Hof, Arbeit, Burg, Fürsten, Handel, Leute) und Marken im Menü
- `klang.js`: alle Klänge, im Gerät erzeugt
- `bilder.js`: Ausschnitte und Gesichter aus den 16 gemalten Karten
- `c_*.webp`: die Karten, `k_*.webp`: die vier Krieger freigestellt, in Teile zerlegt und je Fürst eingefärbt, `teile.json`: Lage der Teile und Gelenke
- `karten_schneiden.py`, `karten_figuren.py`: erzeugen diese Dateien aus dem Kartenbogen (`q.png`)
- Schriften: Almendra und Alegreya (SIL Open Font License, Texte liegen bei)

- `chronik.js`: die Chronik als Buch zum Blättern (Einband, Inhalt, Kapitel je Jahreszeit). Test: `buchtest.js`.
