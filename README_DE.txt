JARVIS / ULTRON – KI + Windows-Agent
=====================================
INSTALLATION
1. ZIP unter Windows 11 entpacken.
2. Python 3.11+ installieren (falls nötig) und „Add python.exe to PATH“ aktivieren.
3. SETUP_JARVIS.bat doppelklicken.
4. Eigenen OpenAI-API-Schlüssel eingeben.
5. Browser öffnet http://127.0.0.1:8765.
6. Mikrofonfreigabe erteilen; Live-Mithören starten.

ENTHALTEN
- Echter KI-Chat über die OpenAI Responses API.
- Deutsche Sprachausgabe und Browser-Spracherkennung.
- JARVIS-/ULTRON-Modus.
- Windows-App-Start: Chrome, Discord, Spotify, Steam, Datei-Explorer, Einstellungen.
- Sicher begrenzte Allowlist; keine freie PowerShell-/CMD-Ausführung.

SICHERHEIT / KOSTEN
- Agent lauscht nur auf 127.0.0.1 (nicht öffentlich im Internet).
- API-Key bleibt lokal in jarvis_key.txt und wird nicht an den Browser gesendet.
- Datei nicht teilen und nicht zu GitHub hochladen.
- OpenAI API wird separat von ChatGPT abgerechnet: https://platform.openai.com/api-keys
- Destruktive Aktionen wie Löschen sind nicht implementiert.

GRENZEN
- PC-Steuerung setzt voraus, dass dieser Agent auf dem PC läuft.
- iPhone-Fernzugriff ist in dieser ZIP bewusst nicht freigeschaltet. Dafür braucht es einen HTTPS-Relay mit Authentifizierung.
- iOS kann Mikrofonzugriff im Hintergrund pausieren; die PWA muss aktiv bleiben.
- Standardmodell: gpt-5.4-mini. Falls für dein API-Projekt nicht verfügbar, in windows_agent/server.py anpassen.
