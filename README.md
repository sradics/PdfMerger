# PDF Merger

Ein einfaches Python-Tool zum Zusammenführen von PDF-Dateien.

## Installation

1. Stelle sicher, dass Python 3.7 oder höher installiert ist
2. Erstelle das virtuelle Environment und installiere die Abhängigkeiten:

```bash
./setup.sh
```

Alternativ manuell:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Verwendung

### Einfacher Aufruf mit Shell-Skript (empfohlen)

Das Shell-Skript aktiviert automatisch das virtuelle Environment:

```bash
./pdf_merger.sh [OPTIONEN]
```

### Option 1: Liste von PDF-Dateien

Führe mehrere PDF-Dateien über die Kommandozeile zusammen:

```bash
./pdf_merger.sh -o output.pdf file1.pdf file2.pdf file3.pdf
```

Oder mit dem langen Flag:

```bash
./pdf_merger.sh --output output.pdf --files file1.pdf file2.pdf file3.pdf
```

### Option 2: Alle PDFs aus einem Verzeichnis

Führe alle PDF-Dateien aus einem Verzeichnis zusammen:

```bash
./pdf_merger.sh -d /pfad/zum/verzeichnis -o output.pdf
```

### Option 3: Rekursiv durch Unterverzeichnisse

Durchsuche auch Unterverzeichnisse nach PDF-Dateien:

```bash
./pdf_merger.sh -d /pfad/zum/verzeichnis -r -o output.pdf
```

### Manueller Aufruf (ohne Shell-Skript)

Falls du das Programm direkt aufrufen möchtest:

```bash
source venv/bin/activate
python pdf_merger.py [OPTIONEN]
deactivate
```

## Optionen

- `-o, --output`: Pfad für die ausgegebene PDF-Datei (erforderlich)
- `-f, --files`: Liste von PDF-Dateien, die zusammengeführt werden sollen
- `-d, --directory`: Verzeichnis, aus dem alle PDF-Dateien zusammengeführt werden sollen
- `-r, --recursive`: Durchsuche auch Unterverzeichnisse (nur mit `-d/--directory`)

**Hinweis:** Entweder `--files` oder `--directory` muss angegeben werden.

## Beispiele

```bash
# Alle PDFs aus dem aktuellen Verzeichnis zusammenführen:
./pdf_merger.sh -d . -o merged.pdf

# Spezifische Dateien zusammenführen:
./pdf_merger.sh -o merged.pdf dokument1.pdf dokument2.pdf dokument3.pdf

# Rekursiv alle PDFs aus einem Verzeichnis:
./pdf_merger.sh -d ./dokumente -r -o alle_dokumente.pdf
```
