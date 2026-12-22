# csv-cleaner-tool

Small script I use to clean messy csv files before working with the data.

It trims extra spaces, drops empty rows and removes duplicate rows. Column names are cleaned too. The duplicate check runs after cleaning, so rows that only differ by extra spaces still count as duplicates.

## Usage

Clean a file and write the result to cleaned.csv:

    python3 clean_csv.py sample_messy.csv

Choose the output file name:

    python3 clean_csv.py sample_messy.csv -o output.csv

Remove duplicates using only some columns. Rows with the same values in those columns are treated as duplicates even if other columns differ:

    python3 clean_csv.py sample_messy.csv --key "Product Name"

    python3 clean_csv.py sample_messy.csv --key "Product Name,City"

## Sample

sample_messy.csv has 9 data rows with extra spaces, blank rows and repeated products. Running the script on it drops 2 empty rows and 3 duplicate rows and writes 4 clean rows. The result is saved in sample_cleaned.csv.

## Notes

Only the Python standard library is used, so nothing needs to be installed. Files saved from Excel are read correctly even when the first column name carries a hidden byte order mark. Short rows are padded with empty values so every row keeps the same width.
