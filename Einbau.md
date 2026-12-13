# Kaffee PURA · Kopf- und Fußzeile für Shopware

**Zum Einbau werden nur die vier Dateien im Ordner Shopware benötigt.** Für alle Nachrichtentypen ist dieselbe Vorlage vorgesehen. Die Datei PURA_Vorschau.html dient zur lokalen Ansicht und zum Export. Sie enthält Bedienelemente, Schriften und eine Beispielbestellung und gehört nicht in den Shop.

## In Shopware einbauen

1. Im deutschen Verkaufskanal zuerst die vorhandene Kopf- und Fußzeile sichern. In Shopware 6.7 unter Einstellungen → Inhalte → E-Mail-Templates → Header und Footer den passenden Eintrag und die Sprache Deutsch auswählen. Die Menübezeichnung kann in anderen Versionen abweichen.
2. Den Quelltext der vier Dateien aus einem Texteditor in die zugehörigen Felder übernehmen.

| Feld in Shopware | Datei |
| --- | --- |
| Header HTML | Shopware/Header.html |
| Footer HTML | Shopware/Footer.html |
| Header Plaintext | Shopware/Header.txt |
| Footer Plaintext | Shopware/Footer.txt |

3. Die HTML-Dateien bilden zusammen einen Rahmen von höchstens 600 Pixeln Breite. Der Header öffnet die Tabelle für den Nachrichtentext und der Footer schließt sie. Beide Teile gemeinsam einsetzen. Die Leerzeilen in den Textdateien trennen den variablen Inhalt von der Signatur.
4. Anrede, Twig-Variablen, Bestellnummer, Gastlogik und personalisierte Links bleiben im vorhandenen Nachrichtenteil. Enthält dieser schon ein komplettes HTML-Dokument, dort nur den Inhaltsbereich verwenden, damit die äußere Tabelle nicht doppelt ist. Vorhandene feste Schriftangaben im Nachrichtenteil separat prüfen. Der Standardrahmen kann sie nicht überschreiben.
5. Die Felder vor der Freigabe mit einer Gastbestellung und einem Kundenkonto prüfen. Bei langen Links eine aussagekräftige Linkbeschriftung verwenden. Bei einer Testsendung in Gmail, Outlook und Apple Mail auch Bilder ausblenden und Links prüfen. Die Angaben zum Unternehmen folgen dem [Impressum](https://www.kaffeepura.de/Impressum/). Den gewünschten Umfang der Fußzeile vor der Freigabe mit Kaffee PURA abstimmen.

## Test und Rückkehr zur vorherigen Fassung

- Im Testsystem zunächst eine Vorschau und dann einen echten Testversand an ein internes Postfach auslösen. In der Nachricht müssen genau ein Header und ein Footer stehen. HTML und Klartext getrennt lesen. Auch eine Nachricht ohne Bestelldaten testen.
- Logo, E-Mail, Telefonnummer, Shop, Impressum und Datenschutz prüfen. Die Darstellung in einem schmalen Fenster, mit vergrößertem Text, ohne Bilder und im Dunkelmodus vergleichen. Für personalisierte Links nur Testdaten verwenden.
- Bei einer Abweichung die bisherige Zuweisung zum Verkaufskanal wiederherstellen oder alle vier zuvor gesicherten Feldinhalte gemeinsam zurückspielen. Anschließend eine weitere Testmail prüfen.

## Darstellung und Dateigröße

Die Kopfzeile lädt das vorhandene Logo über die öffentliche HTTPS-Adresse des Shops. Die lokale PNG-Kopie dient als Reserve. Die beiden HTML-Teile haben zusammen 3.865 Byte. Im Browser ist die Kopfzeile bei 600 Pixeln Breite rund 77 Pixel hoch und die Fußzeile rund 160 Pixel. Bei schmaleren Fenstern wächst die Höhe mit den Zeilenumbrüchen.

Die Dateien nennen nur Noto Sans und Alegreya als konkrete Schriftfamilien. Sind sie nicht verfügbar, wählt das Mailprogramm eine allgemeine Ersatzschrift. Der Text bleibt vergrößerbar und kopierbar. Der Standardversand lädt keine externen Schriftdateien. In der Vorschau sind die zwei Schriften für die lokale Darstellung eingebettet.

## Optional mit eigenen Webfonts

- Für Webfonts die beiden WOFF2-Dateien unter Webfonts gemeinsam im selben öffentlichen HTTPS-Ordner bereitstellen. Die Dateinamen beibehalten, den MIME-Typ font/woff2 verwenden und das Laden von anderen Ursprüngen für diese öffentlichen Schriftdateien ermöglichen. Nur den Ordner unter „Eigene Webfonts einbinden“ eintragen und Header.html herunterladen. Die Nutzung im Postfach hängt vom jeweiligen Programm ab. Die Schriftdateien sind auf den deutschen und westeuropäischen Zeichenvorrat reduziert. Die OFL-Lizenzen liegen bei.

Die Auswahl zwischen Anfrage und Zahlung sowie die Anzeigeoptionen für Bilder und Schriften ändern nur die Vorschau. Die vier Dateien für Shopware bleiben frei von Beispielinhalten.

## Farben und Schriften

Die Vorlage übernimmt Espressobraun und Creme aus dem [PURA-Shop](https://www.kaffeepura.de/). Die Farbwerte sind direkt in den Tabellenzellen und Links gesetzt, damit die Mail auch ohne externes Stylesheet lesbar bleibt.

| Element | Farbe | Typografie bei verfügbarer Schrift |
| --- | --- | --- |
| Kopfzeile | Creme #FBF1DC, Text #3A2013 | Alegreya 19 px |
| Inhalt | Weiß #FFFFFF, Text #2B2421 | Noto Sans 16 px bei 24 px Zeilenhöhe |
| Fußzeile | Espressobraun #3A2013 | Alegreya 21 px für die Kontaktzeile |
| E-Mail und Telefon | Weiß #FFFFFF, unterstrichen | Noto Sans 14,5 px |
| Firmenanschrift | #F2EBE6 | Noto Sans 12,5 px |
| Weblinks | #FFFCF8, unterstrichen | Noto Sans 13 px |

Der rechnerische Kontrast der Schrift im Footer liegt zwischen 12,75 und 15,04 zu 1. Diese Werte gelten für die definierten Farben. Automatische Änderungen einzelner Mailprogramme im Dunkelmodus müssen im Postfach beurteilt werden.

Für die bearbeitbare Illustrator-Datei sind [Alegreya Regular](https://fonts.google.com/specimen/Alegreya) und [Noto Sans Regular und Bold](https://fonts.google.com/noto/specimen/Noto+Sans) als Desktop-Schriften erforderlich. Die beiden Zeichenflächen sind für die Gestaltung im doppelten Maßstab angelegt. Die WOFF2-Dateien dienen dem Browser und dafür geeigneten Mailprogrammen.

## Technische Quellen

- [Shopware 6.7 · E-Mail-Templates und die vier Eingabefelder](https://docs.shopware.com/de/shopware-6/konfiguration/einstellungen/shop/e-mail-templates/)
- [Shopware Core · Zusammensetzen von Header, Inhalt und Footer](https://github.com/shopware/shopware/blob/trunk/src/Core/Content/MailTemplate/Service/MailTemplateContentBuilder.php)
- [Google · CSS in Gmail](https://developers.google.com/workspace/gmail/design/css)
- [Can I email · Unterstützung von @font-face](https://www.caniemail.com/features/css-at-font-face/)
- [Litmus · Webfonts nach Mailprogramm](https://www.litmus.com/blog/the-ultimate-guide-to-web-fonts)
- [Microsoft · Externe Bilder im klassischen Outlook](https://support.microsoft.com/en-us/outlook/block-or-unblock-automatic-picture-downloads-in-classic-outlook-email-messages)
- [W3C · Text und Bildmarken](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text.html)
- [Mailchimp · Bildformate und Breite von E-Mails](https://mailchimp.com/help/about-template-images/)
- [Mailchimp · Abschneiden langer Nachrichten in Gmail](https://mailchimp.com/help/gmail-is-clipping-my-email/)
