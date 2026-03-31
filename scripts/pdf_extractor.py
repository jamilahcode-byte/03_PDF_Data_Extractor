# =============================
# Day 3 PDF Extraction - Colab
# =============================

# Install necessary libraries
!pip install pdfplumber pandas --quiet

import pdfplumber
import pandas as pd
import requests
import os

# --- Step 1: Download a sample PDF (~100KB) ---
pdf_url = "https://www.irs.gov/pub/irs-pdf/f1040.pdf" # Changed to a different sample PDF with tables
pdf_path = "sales_report.pdf"

# Download the PDF
r = requests.get(pdf_url)
with open(pdf_path, "wb") as f:
    f.write(r.content)

print(f"✅ PDF downloaded: {pdf_path}")

# --- Step 2: Extract tables using pdfplumber ---
all_tables = []

with pdfplumber.open(pdf_path) as pdf:
    for i, page in enumerate(pdf.pages):
        tables = page.extract_tables()
        if tables:
            print(f"Page {i+1}: {len(tables)} tables found")
        for table in tables:
            # Ensure header exists and has content before processing
            if table and len(table) > 0:
                header = table[0]
                # Handle potential duplicate column names by making them unique
                seen = {}
                unique_header = []
                for item in header:
                    if item is None:
                        item_str = 'Unnamed'
                    else:
                        item_str = str(item)

                    original_item_str = item_str
                    count = 1
                    while item_str in seen:
                        item_str = f"{original_item_str}_{count}"
                        count += 1
                    seen[item_str] = True
                    unique_header.append(item_str)

                # Convert table to DataFrame using the unique header
                df = pd.DataFrame(table[1:], columns=unique_header)
                all_tables.append(df)
            else:
                print(f"⚠️ Skipped empty table on page {i+1}")

# --- Step 3: Combine all tables ---
if all_tables:
    # Use join='outer' to handle differing column sets gracefully
    df_final = pd.concat(all_tables, ignore_index=True, join='outer')
    # Optional: clean numeric columns
    for col in df_final.columns:
        if pd.api.types.is_string_dtype(df_final[col]):
            df_final[col] = df_final[col].str.replace(',', '', regex=False)  # remove thousands separator
            df_final[col] = pd.to_numeric(df_final[col], errors='ignore')

    # --- Step 4: Save as CSV ---
    csv_path = "sales_report_extracted.csv"
    df_final.to_csv(csv_path, index=False)
    print(f"✅ CSV saved: {csv_path}")
    print(df_final.head(10))
else:
    print("⚠️ No tables found in PDF")