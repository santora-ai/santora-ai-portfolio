# Build 1 - Command-Line Data Cleaner

## What I used 
- Python, with a Sales class in its own module (sale.py) plus clean_amount
- csv DictReader and DictWriter to read and write the files
- try/except to skip broken rows 
- A set to spot duplicate sales 
- sys.argv so the input and output files are chosen on the command line 

## What it does
- Reads a messy sales CSV given on the command line
- Cleans dollar amounts, skips broken rows, drops duplicates
- Writes a tidy CSV and prints a summary

## What I would do next
- Add dates of purchase
- Add column for totals