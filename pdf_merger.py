#!/usr/bin/env python3
"""
PDF Merger - Einfaches Tool zum Zusammenführen von PDF-Dateien
"""

import argparse
import os
import sys
from pathlib import Path
from pypdf import PdfWriter, PdfReader


def merge_pdfs_from_list(pdf_files, output_path):
    """
    Führt eine Liste von PDF-Dateien zu einer Datei zusammen.
    
    Args:
        pdf_files: Liste von Pfaden zu PDF-Dateien
        output_path: Pfad für die ausgegebene PDF-Datei
    """
    writer = PdfWriter()
    
    # Prüfe, ob alle Dateien existieren
    for pdf_file in pdf_files:
        if not os.path.exists(pdf_file):
            print(f"Fehler: Datei '{pdf_file}' wurde nicht gefunden.", file=sys.stderr)
            sys.exit(1)
        if not pdf_file.lower().endswith('.pdf'):
            print(f"Warnung: '{pdf_file}' ist keine PDF-Datei. Überspringe...", file=sys.stderr)
            continue
        
        try:
            reader = PdfReader(pdf_file)
            for page in reader.pages:
                writer.add_page(page)
            print(f"Hinzugefügt: {pdf_file}")
        except Exception as e:
            print(f"Fehler beim Lesen von '{pdf_file}': {e}", file=sys.stderr)
            sys.exit(1)
    
    # Schreibe die zusammengeführte PDF
    try:
        with open(output_path, 'wb') as output_file:
            writer.write(output_file)
        print(f"\n✓ Erfolgreich zusammengeführt: {output_path}")
        print(f"  {len(writer.pages)} Seiten insgesamt")
    except Exception as e:
        print(f"Fehler beim Schreiben der Ausgabedatei: {e}", file=sys.stderr)
        sys.exit(1)


def merge_pdfs_from_directory(directory, output_path, recursive=False):
    """
    Führt alle PDF-Dateien aus einem Verzeichnis zusammen.
    
    Args:
        directory: Pfad zum Verzeichnis
        output_path: Pfad für die ausgegebene PDF-Datei
        recursive: Ob auch Unterverzeichnisse durchsucht werden sollen
    """
    if not os.path.isdir(directory):
        print(f"Fehler: '{directory}' ist kein Verzeichnis.", file=sys.stderr)
        sys.exit(1)
    
    # Finde alle PDF-Dateien
    pdf_files = []
    directory_path = Path(directory)
    
    if recursive:
        pdf_files = sorted(directory_path.rglob('*.pdf'))
    else:
        pdf_files = sorted(directory_path.glob('*.pdf'))
    
    if not pdf_files:
        print(f"Keine PDF-Dateien in '{directory}' gefunden.", file=sys.stderr)
        sys.exit(1)
    
    print(f"Gefundene PDF-Dateien ({len(pdf_files)}):")
    for pdf_file in pdf_files:
        print(f"  - {pdf_file}")
    
    # Konvertiere Path-Objekte zu Strings
    pdf_files_str = [str(pdf) for pdf in pdf_files]
    
    merge_pdfs_from_list(pdf_files_str, output_path)


def main():
    parser = argparse.ArgumentParser(
        description='Führt PDF-Dateien zu einer PDF zusammen.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Beispiele:
  # Liste von Dateien:
  %(prog)s -o output.pdf file1.pdf file2.pdf file3.pdf
  
  # Alle PDFs aus einem Verzeichnis:
  %(prog)s -d /path/to/pdfs -o output.pdf
  
  # PDFs aus Verzeichnis rekursiv:
  %(prog)s -d /path/to/pdfs -r -o output.pdf
        """
    )
    
    # Output-Argument
    parser.add_argument(
        '-o', '--output',
        required=True,
        help='Pfad für die ausgegebene PDF-Datei'
    )
    
    # Entweder Dateien oder Verzeichnis
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        '-f', '--files',
        nargs='+',
        help='Liste von PDF-Dateien, die zusammengeführt werden sollen'
    )
    group.add_argument(
        '-d', '--directory',
        help='Verzeichnis, aus dem alle PDF-Dateien zusammengeführt werden sollen'
    )
    
    # Rekursiv-Option (nur mit Verzeichnis sinnvoll)
    parser.add_argument(
        '-r', '--recursive',
        action='store_true',
        help='Durchsuche auch Unterverzeichnisse (nur mit -d/--directory)'
    )
    
    args = parser.parse_args()
    
    # Prüfe rekursiv-Flag nur mit Verzeichnis
    if args.recursive and not args.directory:
        print("Fehler: --recursive kann nur mit --directory verwendet werden.", file=sys.stderr)
        sys.exit(1)
    
    # Führe die Zusammenführung durch
    if args.files:
        merge_pdfs_from_list(args.files, args.output)
    elif args.directory:
        merge_pdfs_from_directory(args.directory, args.output, args.recursive)


if __name__ == '__main__':
    main()
