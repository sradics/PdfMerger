#!/bin/bash
# Setup-Skript für PDF Merger

echo "Erstelle virtuelles Environment..."
python3 -m venv venv

echo "Aktiviere virtuelles Environment..."
source venv/bin/activate

echo "Installiere Abhängigkeiten..."
pip install --upgrade pip
pip install -r requirements.txt

echo "✓ Setup abgeschlossen!"
echo ""
echo "Um das Programm zu verwenden:"
echo "  ./pdf_merger.sh [OPTIONEN]"
echo ""
echo "Oder manuell:"
echo "  source venv/bin/activate"
echo "  python pdf_merger.py [OPTIONEN]"
