import sys
from parsers import parse_log, parse_billing
from report import summarize_logs, summarize_billing, print_tables, save_outputs

def main():
    if len(sys.argv) < 3:
        print("Usage: python main.py <app.log> <billing.csv>")
        sys.exit(1)

    log_path = sys.argv[1]
    billing_path = sys.argv[2]

    try:
        log_entries, malformed_count = parse_log(log_path)
        billing_rows = parse_billing(billing_path)
    except FileNotFoundError as e:
        print(f"Error: Input file not found ({e.filename})")
        sys.exit(1)

    log_summary = summarize_logs(log_entries)
    billing_summary = summarize_billing(billing_rows)

    print_tables(log_summary, malformed_count, billing_summary)
    save_outputs(log_summary, malformed_count, billing_summary)

if __name__ == "__main__":
    main()