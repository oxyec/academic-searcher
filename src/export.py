"""
CSV export helper used by the CLI path to append individual result rows to a timestamped output file.
"""
import csv
import os
from datetime import datetime
from .config import OUTPUT_CSV
from .utils import clean_text

def save_to_csv(data_row):
    """
    Appends a single result row to the output CSV file, creating the file with headers if it does not yet exist.
    """
    file_exists = os.path.isfile(OUTPUT_CSV)

    # 1. More descriptive Column Headers
    fieldnames = [
        'Search Query',
        'Source',
        'Title',
        'Authors',
        'Year',
        'Venue/Journal',  # New Column
        'DOI',
        'Open Access Status',
        'PDF Link',
        'URL',
        'Date Accessed',
        'Citations',
        'Abstract',
        'Relevance Score',
        'Source Count',
    ]

    # Map the internal keys to the nice CSV headers
    row_mapping = {
        'Search Query': clean_text(data_row.get('query')),
        'Source': data_row.get('source'),
        'Title': clean_text(data_row.get('title')),
        'Authors': clean_text(data_row.get('authors')),
        'Year': data_row.get('year'),
        'Venue/Journal': clean_text(data_row.get('venue')),
        'DOI': data_row.get('doi'),
        'Open Access Status': data_row.get('oa_status'),
        'PDF Link': data_row.get('pdf_link'),
        'URL': data_row.get('url'),
        'Date Accessed': datetime.now().strftime("%Y-%m-%d %H:%M"),
        'Citations': data_row.get('citations', 0),
        'Abstract': clean_text(data_row.get('abstract')),
        'Relevance Score': data_row.get('score', 0),
        'Source Count': data_row.get('source_count', 1),
    }

    # 2. Open with 'utf-8-sig' for Excel support and QUOTE_ALL for safety
    with open(OUTPUT_CSV, "a", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)
        if not file_exists:
            writer.writeheader()
        writer.writerow(row_mapping)
