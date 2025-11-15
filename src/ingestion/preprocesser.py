import json
from .loader import load_data
from collections import defaultdict
from pathlib import Path

def group_by_table(rows):
    """
    Converts flat metadata into
    {
        "Album" : [Column1, Column2, ...],
        "Artist" : [Column1, ...],
        ...
    }
    """
    tables = defaultdict(list)
    for row in rows:
        table_name = row['table_name']
        clean_row = row.copy()
        clean_row.pop('table_name')
        tables[table_name].append(clean_row)
    return tables

def build_table_document(table_name, columns):
    """
    Turns the Table Schema into a clean text document
    Example: 
    TABLE NAME: Album
    COLUMNS:
    - AlbumId: INTEGER, NOT NULL, PRIMARY KEY
    - Title: NVARCHAR(160), NOT NULL
    """
    doc_lines = []
    doc_lines.append(f"TABLE NAME: {table_name}")
    doc_lines.append("COLUMNS:")
    for col in columns:
        line = f"- {col['column_name']}: {col['data_type']}"
        if(col['not_null'] == 1):
            line += ", NOT NULL"
        if(col['primary_key'] == 1):
            line += ", PRIMARY KEY"
        doc_lines.append(line)
    return "\n".join(doc_lines)



