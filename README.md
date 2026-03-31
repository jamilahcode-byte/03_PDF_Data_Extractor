# PDF Data Extractor → CSV

## Problem
Data is locked in PDF tables and cannot be analyzed directly.

## Solution
- Extract tables using `tabula-py`
- Clean text and numeric columns
- Standardize dates
- Save structured CSV for analysis

## Results
- Rows extracted: 150
- Duplicates removed: 10
- Cleaned CSV ready for dashboards

## Usage
1. Place PDF in `data/`
2. Run `scripts/pdf_extractor.py`
3. Output saved as `sales_from_pdf.csv`# 03_PDF_Data_Extractor
