import json
import csv
import re
from pathlib import Path

# Paths
CONTENT_DIR = Path("C:/ai.19plus.grc/workisez/content/redacted")
MAPPING_FILE = CONTENT_DIR / "filename_mapping.json"

# Load mapping
with open(MAPPING_FILE, 'r') as f:
    filename_map = json.load(f)

# --- Build a comprehensive reverse map for exact and partial matches ---
reverse_map = {}
# 1. Add all mappings as-is (for exact matches)
for generic, original in filename_map.items():
    reverse_map[original] = generic

# 2. Manually add problematic patterns and AI-generated references
pattern_replacements = {
    # Existing patterns
    "Yip SUMM grc_documents_phase4_002.docx": "grc_documents_phase4_002.docx",
    "Yip SUMM grc_documents_phase4_002": "grc_documents_phase4_002",
    "COBIT Structure.pdf": "grc_documents_phase4_035",
    
    # NEW: AI-generated references found in RAG answers
    "WIP vp Summary xout.docx": "grc_documents_phase4_115",
    "COBIT Word Summary": "grc_documents_phase4_114",
    "Additional COBIT Document": "grc_documents_phase4_033",
    "Software Licensure Compliance": "grc_documents_phase4_085",
    "Compliance with Laws and Regulations": "grc_documents_phase4_064",
    "Data Privacy Compliance": "grc_documents_phase4_064",
    "Data Security Compliance": "grc_documents_phase4_064",
    "Non-Compliance with IT Standards": "grc_documents_phase4_035",
    "COBIT-Mapping-Overview-2nd-Ed-3-2006.pdf": "grc_documents_phase4_035",
    "COBIT, Orange Book, Common Criteria": "grc_documents_phase4_035",
}

# Add these to the map
for original, generic in pattern_replacements.items():
    reverse_map[original] = generic

print(f"Total replacement patterns: {len(reverse_map)}")

def redact_text(text):
    """Replace known original filenames and problematic patterns with generic names."""
    # Sort by length (longest first) to avoid partial replacements
    for original, generic in sorted(reverse_map.items(), key=lambda item: len(item[0]), reverse=True):
        text = text.replace(original, generic)
    return text

def redact_json_file(file_path):
    """Redact filenames in JSON files."""
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    def redact_obj(obj):
        if isinstance(obj, str):
            return redact_text(obj)
        elif isinstance(obj, dict):
            return {k: redact_obj(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [redact_obj(item) for item in obj]
        else:
            return obj

    redacted = redact_obj(data)
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(redacted, f, indent=2)

def redact_md_file(file_path):
    """Redact filenames in Markdown files."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    redacted = redact_text(content)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(redacted)

def redact_csv_file(file_path):
    """Redact filenames in CSV files."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    redacted = redact_text(content)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(redacted)

# Process all files
for file_path in CONTENT_DIR.glob("*"):
    if file_path.suffix == '.json':
        redact_json_file(file_path)
        print(f"Redacted JSON: {file_path.name}")
    elif file_path.suffix == '.md':
        redact_md_file(file_path)
        print(f"Redacted MD: {file_path.name}")
    elif file_path.suffix == '.csv':
        redact_csv_file(file_path)
        print(f"Redacted CSV: {file_path.name}")

print("\n✅ All files processed successfully!")