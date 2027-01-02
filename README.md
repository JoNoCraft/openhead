# OpenHead

Oberfläche für ein eigenes Auto-Radio, als eine einzige HTML-Datei. Später soll daraus **OpenHead OS** werden (Debian mit Chromium).

**Ausprobieren:** https://jonocraft.github.io/openhead/

## Was schon geht

- **Navi:** Karte, Zielsuche, Route mit deutschen Ansagen, Zwischenstopps, Spurassistent, Tacho, Tempolimits aus OpenStreetMap mit abschaltbarer Warnung, Demo-Fahrt mit realistischem Fahrverhalten
- **Orte:** Detailansicht mit Fotos, Heimadresse mit „Nach Hause“-Knopf
- **RadioBrowser:** Internetradio mit Suche, Favoriten, Senderlogo (im Store installieren)
- **Klima (Attrappe):** Leiste unten mit ausklappbarem Panel, bei VW im Climatronic-Aufbau, bei Opel mit drei Drehreglern wie im Astra G, bei BMW wie im E46, bei Ford wie im Kuga
- **Suche:** mit Favoriten (Stern) und letzten Zielen, Tastatur erscheint beim Antippen des Suchfelds
- **Drumherum:** Einrichtungsassistent, Dunkelmodus, Format für 4 DIN, Klingelton und Bediensounds

## Noch Attrappe

Telefon, Bluetooth, AirPlay, CarPlay, Android Auto, FM, DAB+, Kamera, Klima und Fahrzeugdaten sehen nur so aus.

## Geplant

- Eigene Sprachausgabe mit [Piper](https://github.com/OHF-Voice/piper1-gpl), damit Ansagen das Radio nicht mehr unterbrechen, später mit eigener Stimme
- Das Ganze als OpenHead OS

## Gut zu wissen

- Die Karte braucht WebGL und Internet.
- **Fürs Auto:** `car.html` liegt lokal auf dem Gerät, enthält Schrift und Symbole und läuft ohne Netz abgespeckt. Sobald GitHub erreichbar ist, wechselt sie zur Online-Version. Neu bauen mit `build-car.py`. Ohne Netz startet eine abgespeckte Oberfläche ohne Navi und Radio (nach einem ersten Besuch mit Internet).
- Einstellungen, Heimadresse und Favoriten bleiben im Browser auf dem jeweiligen Gerät. Für Suche und Route gehen Anfrage und Standort an die Dienste unten.
- Ein Prototyp: nicht während der Fahrt bedienen und im Zweifel den Schildern glauben.

## Dienste und Daten

- Karte: [MapLibre GL JS](https://maplibre.org) mit [OpenFreeMap](https://openfreemap.org), Daten © [OpenStreetMap](https://www.openstreetmap.org/copyright)-Mitwirkende
- Suche: [Photon](https://photon.komoot.io), Ortsdetails: [Nominatim](https://nominatim.org)
- Routen: [Valhalla](https://github.com/valhalla/valhalla) auf den Servern der FOSSGIS
- Fotos: [Wikimedia Commons](https://commons.wikimedia.org), Lizenz steht beim jeweiligen Bild
- Radio: [radio-browser.info](https://www.radio-browser.info)
- Schrift und Symbole: Barlow und Material Symbols von Google Fonts
