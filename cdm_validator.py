import csv

def validate_cdm(input_file, output_file):
    seen_codes = set()
    invalid_rows = []
    valid_rows = []

    with open(input_file, mode='r', newline='', encoding='utf-8') as infile:
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames

        for row in reader:
            code = row.get('HCPCS', '').strip()
            revenue = row.get('Revenue Code', '').strip()

            # Check duplicate HCPCS
            if code in seen_codes:
                row['Error'] = 'Duplicate HCPCS'
                invalid_rows.append(row)
                continue
            else:
                seen_codes.add(code)

            # Basic validity checks for Revenue Code
            if not revenue.isdigit() or len(revenue) != 4:
                row['Error'] = 'Invalid Revenue Code'
                invalid_rows.append(row)
                continue

            # Passed all checks
            row['Error'] = ''
            valid_rows.append(row)

    # Output combined report
    with open(output_file, mode='w', newline='', encoding='utf-8') as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames + ['Error'])
        writer.writeheader()
        writer.writerows(valid_rows + invalid_rows)

    print(f"Validation complete! Cleaned file saved as {output_file}")


if __name__ == "__main__":
    # Example usage – change filenames as needed
    validate_cdm("cdm_input.csv", "cleaned_cdm_output.csv")
