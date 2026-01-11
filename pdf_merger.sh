#!/bin/bash
# Shell-Skript zum einfachen Aufrufen des PDF Merger

# Hole das Verzeichnis, in dem sich das Skript befindet
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Prüfe, ob venv existiert
if [ ! -d "venv" ]; then
    echo "Fehler: Virtuelles Environment nicht gefunden!"
    echo "Bitte führe zuerst ./setup.sh aus, um das Environment zu erstellen."
    exit 1
fi

# Aktiviere das virtuelle Environment
source venv/bin/activate

# Rufe das Python-Skript mit allen übergebenen Argumenten auf
python pdf_merger.py "$@"

# Speichere den Exit-Code
EXIT_CODE=$?

# Deaktiviere das virtuelle Environment
deactivate

# Gebe den Exit-Code weiter
exit $EXIT_CODE
