# Datenschutzerklärung für Raumlicht / Privacy policy for Raumlicht

Stand / Last updated: 2026-12-24

[Deutsch](#deutsch) · [English](#english)

## Deutsch

Raumlicht (`de.soerface.raumlicht`) ist eine Android-App, mit der du LED-Streifen steuerst, auf
denen WLED läuft. Verantwortlich: Sören Wegener, E-Mail: [support@soerface.de](mailto:support@soerface.de).

**Kurz:** Raumlicht hat kein Konto, keine Werbung, keine Analyse- oder Tracking-Dienste und
keinen eigenen Server. Wir erhalten keine Daten von dir. Die App spricht nur mit deinen
WLED-Geräten in deinem lokalen Netzwerk.

### Welche Daten die App verarbeitet

- **Lokales Netzwerk.** Um WLED-Geräte zu finden, sucht die App in deinem WLAN (mDNS und Anfragen
  an die Adressen deines Netzes) und fragt gefundene Geräte nach ihrem Status (`/json/info`). Die
  Farben der LEDs sendet sie als Echtzeit-Datenstrom (DDP) an deine WLED-Geräte. Dieser Verkehr
  bleibt in deinem lokalen Netzwerk; Adressen, Namen und MAC-Adressen deiner Geräte werden nur auf
  dem Handy gespeichert.
- **Kamera.** Die Kamera wird nur verwendet, während du deine LEDs einmisst (2D- oder
  3D-Kalibrierung) oder Streifen zuordnest („Welcher Streifen ist wo?“). Die Bilder werden auf dem
  Handy ausgewertet. Ein Foto der Kalibrierung wird als Hintergrund der LED-Karte im
  App-Speicher abgelegt. Es verlässt das Handy nur, wenn du selbst eine Sicherung exportierst
  (siehe unten).
- **Mikrofon.** Das Mikrofon ist nur an, solange „React to music“ eingeschaltet ist und ein Effekt
  läuft (die App zeigt das mit einem roten Punkt an; im Hintergrund über die Benachrichtigung).
  Der Ton wird live auf dem Handy ausgewertet (Takt, Bass, Höhen) und sofort verworfen. Er wird
  nie aufgenommen, gespeichert oder gesendet.
- **Deine Einstellungen.** Räume, Geräte, Kalibrierungen, Gemaltes, Pfade, Presets, Playlists,
  Farben und Einstellungen liegen im privaten Speicher der App auf dem Handy.
- **Benachrichtigungen.** Während Licht im Hintergrund läuft, zeigt die App eine Benachrichtigung
  mit Steuerknöpfen. Sie enthält keine personenbezogenen Daten.

### Sicherungen

- **Export / Import.** Mit „Export backup…“ speicherst du alle Daten der App (einschließlich der
  Kalibrierungsfotos) als eine ZIP-Datei an einem Ort, den du im Dateiauswahldialog von Android
  wählst, z. B. im Handyspeicher oder in einem Cloud-Speicher deiner Wahl. Wohin die Datei geht,
  bestimmst du; für diesen Ort gelten die Bedingungen seines Anbieters.
- **Android-Sicherung.** Wenn du die Sicherung von Android (z. B. Google-Sicherung) eingeschaltet
  hast, kann Android die Daten der App wie bei anderen Apps in deinem Sicherungskonto sichern
  (ohne die Kalibrierungsfotos: die schließt die App davon aus, auch bei der Übertragung auf ein
  neues Handy). Das steuerst du in den Android-Einstellungen; wir erhalten diese Daten nicht.

### Weitergabe

Wir geben keine Daten weiter und verkaufen keine Daten. Die App enthält keine Werbung und keine
Bibliotheken von Drittanbietern, die Daten sammeln.

### Berechtigungen

Kamera (Kalibrierung), Mikrofon (nur für „React to music“), lokales Netzwerk / Internet (nur für
deine WLED-Geräte), Benachrichtigungen und Vordergrunddienst (Licht läuft im Hintergrund weiter),
Wake-Lock (der Datenstrom läuft bei ausgeschaltetem Bildschirm weiter). Du kannst Kamera, Mikrofon
und Benachrichtigungen jederzeit in den Android-Einstellungen entziehen; die übrigen Funktionen
bleiben nutzbar.

### Löschen

Alle Daten der App löschst du, indem du die Daten der App in den Android-Einstellungen löschst
oder die App deinstallierst. Exportierte Sicherungsdateien löschst du dort, wo du sie gespeichert
hast.

### Kinder

Die App richtet sich nicht an Kinder.

### Änderungen und Kontakt

Ändert sich diese Erklärung, steht die neue Fassung unter derselben Adresse. Fragen:
[support@soerface.de](mailto:support@soerface.de).

Raumlicht ist ein unabhängiges Projekt und steht in keiner Verbindung zum WLED-Projekt.

## English

Raumlicht (`de.soerface.raumlicht`) is an Android app for controlling LED strips that run WLED.
Responsible: Sören Wegener, email: [support@soerface.de](mailto:support@soerface.de).

**In short:** Raumlicht has no account, no ads, no analytics or tracking services and no server of
its own. We receive no data from you. The app only talks to your WLED devices on your local
network.

### What data the app processes

- **Local network.** To find WLED devices, the app searches your Wi-Fi (mDNS and requests to the
  addresses of your network) and asks the devices it finds for their status (`/json/info`). It
  sends the LED colours as a realtime stream (DDP) to your WLED devices. This traffic stays on your
  local network; the addresses, names and MAC addresses of your devices are stored on the phone
  only.
- **Camera.** The camera is used only while you calibrate your LEDs (2D or 3D calibration) or
  identify strips ("Which strip is where?"). The pictures are analysed on the phone. One photo of
  the calibration is kept in the app's storage as the background of the LED map. It leaves the
  phone only if you export a backup yourself (see below).
- **Microphone.** The microphone is on only while "React to music" is switched on and an effect is
  playing (the app shows a red dot; in the background, the notification). The sound is analysed
  live on the phone (beat, bass, highs) and discarded immediately. It is never recorded, stored or
  sent.
- **Your settings.** Rooms, devices, calibrations, paintings, paths, presets, playlists, colours
  and settings are kept in the app's private storage on the phone.
- **Notifications.** While light keeps playing in the background, the app shows a notification
  with controls. It contains no personal data.

### Backups

- **Export / import.** "Export backup…" saves all of the app's data (including the calibration
  photos) as one ZIP file wherever you choose in Android's file picker, e.g. phone storage or a
  cloud drive of your choice. You decide where the file goes; that place's provider's terms apply.
- **Android backup.** If you have turned on Android's backup (e.g. Google backup), Android may back
  up the app's data to your backup account like that of other apps (without the calibration
  photos: the app leaves them out, also when moving to a new phone). You control this in Android's
  settings; we do not receive this data.

### Sharing

We do not share or sell any data. The app contains no ads and no third-party libraries that
collect data.

### Permissions

Camera (calibration), microphone (only for "React to music"), local network / internet (only for
your WLED devices), notifications and foreground service (light keeps playing in the background),
wake lock (the stream keeps running with the screen off). You can revoke camera, microphone and
notifications at any time in Android's settings; everything else keeps working.

### Deletion

Delete all of the app's data by clearing its storage in Android's settings or by uninstalling it.
Delete exported backup files where you saved them.

### Children

The app is not directed at children.

### Changes and contact

If this policy changes, the new version is published at the same address. Questions:
[support@soerface.de](mailto:support@soerface.de).

Raumlicht is an independent project and is not affiliated with the WLED project.
