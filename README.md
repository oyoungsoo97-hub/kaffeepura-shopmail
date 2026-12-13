# Kaffee PURA · Shop-Mails

Gemeinsame Kopf- und Fußzeile für deutschsprachige E-Mails in Shopware 6. Die Vorlage umschließt den vorhandenen Nachrichtentext, zum Beispiel bei Anfragen, Bestellungen oder Kontoänderungen. Persönliche Links und Bestelldaten kommen weiterhin aus Shopware.

[Komplettes Paket herunterladen](https://github.com/oyoungsoo97-hub/kaffeepura-shopmail/archive/refs/heads/main.zip) · [Vier Shopware-Dateien](Shopware/) · [Einbau und Tests](Einbau.md) · [Mobile Ansicht](PURA_Shopmail_Mobil.png)

![Beispiel einer Anfrage mit Logo auf Creme, variablem Nachrichtentext und espressobrauner Kontaktzeile](PURA_Shopmail_Desktop.png)

## Schnellstart für die Entwicklung

Für den Einbau reichen die vier Dateien in [Shopware](Shopware/). Es ist kein Build nötig. Die Vorlagen sind für einen Testversand vorbereitet. Die Freigabe und Aktivierung im Shop stehen aus.

1. Im deutschen Verkaufskanal die bisherigen vier Feldinhalte und die Zuordnung sichern.
2. In Shopware 6.7 unter **Einstellungen → Inhalte → E-Mail-Templates → Header und Footer** den passenden Eintrag und die Sprache auswählen.
3. Die folgenden Quellen als UTF-8 im jeweiligen Quelltextfeld einfügen. Beim Kopieren über GitHub die Dateiansicht oder „Raw“ verwenden.

| Feld | Kopiervorlage | Zweck |
| --- | --- | --- |
| Header HTML | [Header.html](Shopware/Header.html) | Logo und Beginn der Inhaltszelle |
| Footer HTML | [Footer.html](Shopware/Footer.html) | Ende der Inhaltszelle, Kontakt, Firma und Links |
| Header Plaintext | [Header.txt](Shopware/Header.txt) | Absender und Shopadresse |
| Footer Plaintext | [Footer.txt](Shopware/Footer.txt) | Kontakt und Firmendaten als Klartext |

**Beide HTML-Teile gemeinsam einsetzen.** Der Header öffnet die Tabelle, der Footer schließt sie. Dazwischen steht der bestehende Mailinhalt mit seinen Twig-Variablen. Keine zweite HTML-Hülle ergänzen. In den TXT-Dateien die Leerzeilen beibehalten.

## Vorschau und Gestaltung

Nach dem Entpacken [PURA_Vorschau.html](PURA_Vorschau.html) lokal im Browser öffnen. Die Vorschau funktioniert offline. Sie zeigt zwei fiktive Nachrichten, simuliert Mobilansicht, blockierte Bilder und Ersatzschriften und exportiert die vier Bausteine einzeln. **Nur die vier Bausteine in Shopware übernehmen.** Die Bedienelemente und Beispieltexte gehören ausschließlich zur Vorschau.

| Bestandteil | Details |
| --- | --- |
| Layout | Fluid bis 600 px. Bei 600 px etwa 77 px Kopfzeile und 160 px Fußzeile. Auf kleinen Bildschirmen wächst die Höhe mit dem Text. |
| Farben | Creme `#FBF1DC`, Espressobraun `#3A2013`, weiße Kontaktlinks und warme hellgraue Firmendaten |
| Schrift | Alegreya für Akzente und Noto Sans für Sachtexte. Bei fehlenden Schriften greift die generische Schriftfamilie des Mailprogramms. |
| Versandgröße | 3.865 Byte HTML und 421 Byte Klartext, jeweils ohne Nachrichtentext. Das externe [Logo](Bilder/logo-black.png) hat 6.545 Byte. |
| Gestaltung | [Illustrator-Datei](PURA_Mail_Header_Footer.ai) mit zwei Zeichenflächen, Vektorlogo und editierbarem Text |
| Optionale Schriften | [Lokale WOFF2-Dateien und OFL-Lizenzen](Webfonts/). Die Standardvorlage lädt keine Webfonts. |

## Änderungen prüfen

Die vier Dateien in `Shopware/` sind die Quelle. Die Beispiele und die Oberfläche der lokalen Vorschau liegen in [Vorschau](Vorschau/). Nach Änderungen an den Quellen die Vorschau neu erzeugen. Das Skript benötigt Python ab 3.9 und verwendet nur die Standardbibliothek.

```sh
python3 Vorschau/build.py
python3 Vorschau/build.py --check
python3 Vorschau/build.py --check --zip PURA_Shopware_HTML_TXT.zip
```

Der zweite Befehl überprüft den zusammengesetzten HTML-Rahmen, Verweise, Schriftfamilien und die Übereinstimmung der herunterladbaren Vorschau mit den Quellen. Der dritte erzeugt zusätzlich ein ZIP mit genau den vier Shopware-Dateien. Die PNG-Ansichten und das Illustrator-Dokument sind separate Gestaltungsdateien.

## Stand der Prüfung

- Lokal in Chrome wurden Anfrage, Zahlungsbeispiel, blockiertes Logo und Ersatzschriften jeweils bei 320, 360, 375, 390, 414, 480, 600 und 760 px geprüft. In allen 32 Fällen blieb die Mail innerhalb der Fensterbreite.
- Alle vier Standardexporte der Vorschau stimmen bytegenau mit den Shopware-Dateien überein.
- Vor der Freigabe die Firmendaten bestätigen, den richtigen Verkaufskanal prüfen und echte Testmails für Gast- und Kundenkonten in Gmail, Outlook und Apple Mail ansehen. Auch im Dunkelmodus prüfen.

Die [Einbauanleitung](Einbau.md) enthält den Rückweg zur vorherigen Fassung, die optionale Schrifteinbindung, Farbwerte und Quellen. Bitte für öffentliche Issues und Beispiele ausschließlich fiktive Daten verwenden.
