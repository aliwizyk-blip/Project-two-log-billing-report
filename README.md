# Log & Billing Report Generator

A modular Python command-line tool that parses application logs and cloud billing records, prints formatted summary tables using tabulate, and generates report.json and report.csv.

## Features
- *Log Analysis:* Counts ERROR and WARNING events per service from app.log while safely skipping and counting malformed lines.
- *Billing Aggregation:* Calculates total spend, total budget, and over-budget status per team from billing.csv.
- *Formatted CLI Output:* Displays clean ASCII grid tables in the terminal via tabulate.
- *Automated Exports:* Writes combined results to report.json and team billing summaries to report.csv.
- *Error Handling:* Prints a clear error message and exits with status code 1 if required input files are missing.

## Project Structure
- main.py – CLI entry point that handles command-line arguments and orchestrates the workflow.
- parsers.py – Functions for parsing app.log and billing.csv.
- report.py – Functions for summarizing metrics, formatting terminal tables, and saving output files.
- requirements.txt – Python package dependencies (tabulate).
- app.log / billing.csv – Sample input files.
- report.json / report.csv – Generated output reports.

## Setup & Installation
1. Create and activate a virtual environment:
   bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   
2. Install dependencies:
   bash
   pip install -r requirements.txt
   

## How to Run
Pass the log file and billing CSV paths as command-line arguments:
bash
python main.py app.log billing.csv