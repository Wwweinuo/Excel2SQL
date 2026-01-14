import pandas as pd
import re
import os
import sys

def generate_sql():
    # Configuration
    base_dir = os.path.dirname(os.path.abspath(__file__))
    excel_path = os.path.join(base_dir, 'resource', '工作簿1.xlsx')
    template_path = os.path.join(base_dir, 'template.sql')
    output_path = os.path.join(base_dir, 'out.sql')

    # Check input files
    if not os.path.exists(template_path):
        print(f"Error: Template file not found at {template_path}")
        return
    
    if not os.path.exists(excel_path):
        print(f"Error: Excel file not found at {excel_path}")
        return

    # Read Template
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            # Read all lines, filter empty ones
            templates = [line.strip() for line in f if line.strip()]
        
        if not templates:
            print("Error: No templates found in template.sql")
            return
    except Exception as e:
        print(f"Error reading template file: {e}")
        return

    # Read Excel
    try:
        # Read Excel, assuming first row (header=0) contains column names
        df = pd.read_excel(excel_path, dtype=str) # Read as string to preserve format
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return

    print(f"Loaded Excel with {len(df)} rows and columns: {df.columns.tolist()}")

    def col_letter_to_index(letter):
        """Convert Excel column letter to 0-based index (A->0, B->1, AA->26)"""
        letter = letter.upper()
        result = 0
        for char in letter:
            result = result * 26 + (ord(char) - ord('A') + 1)
        return result - 1

    # Process and Generate SQL
    generated_count = 0
    try:
        with open(output_path, 'w', encoding='utf-8') as out_f:
            for index, row in df.iterrows():
                for tmpl in templates:
                    # Find placeholders like {ColName}
                    # We look for matches of {Something}
                    # We iterate over unique placeholders found in the template
                    placeholders = set(re.findall(r'\{(\w+)\}', tmpl))
                    
                    sql = tmpl
                    for ph in placeholders:
                        val = None
                        found = False
                        
                        # 1. Try matching by column name
                        if ph in df.columns:
                            val = row[ph]
                            found = True
                        
                        # 2. Try matching by column letter (A, B, C...) if not found
                        if not found and re.match(r'^[A-Za-z]+$', ph):
                            col_idx = col_letter_to_index(ph)
                            if 0 <= col_idx < len(df.columns):
                                val = row.iloc[col_idx]
                                found = True
                        
                        if found:
                            # Handle NULL/NaN
                            if pd.isna(val) or val == 'nan' or val is None:
                                replacement = 'null'
                            else:
                                replacement = str(val)
                            
                            # Replace all occurrences of {ph}
                            sql = sql.replace(f'{{{ph}}}', replacement)
                        else:
                            # Placeholder not in Excel columns
                            print(f"Warning: Row {index+2}, Placeholder {{{ph}}} not found in Excel columns or valid column index.")
                    
                    out_f.write(sql + '\n')
                    generated_count += 1
        
        print(f"Successfully generated {generated_count} SQL statements to: {output_path}")

    except Exception as e:
        print(f"Error generating SQL: {e}")

if __name__ == "__main__":
    generate_sql()
