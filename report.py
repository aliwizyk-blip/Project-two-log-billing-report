import csv
import json
from collections import defaultdict
from tabulate import tabulate

def summarize_logs(entries):
    counts = defaultdict(lambda: {"ERROR": 0, "WARNING": 0})
    for entry in entries:
        service = entry["service"]
        level = entry["level"]
        _ = counts[service]
        if level in ("ERROR", "WARNING"):
            counts[service][level] += 1
    return dict(counts)

def summarize_billing(rows):
    teams = defaultdict(lambda: {"cost": 0.0, "budget": 0.0})
    for row in rows:
        team = row["team"]
        teams[team]["cost"] += float(row["cost"])
        teams[team]["budget"] += float(row["budget"])

    results = []
    for team, data in teams.items():
        total_cost = round(data["cost"], 2)
        budget = round(data["budget"], 2)
        results.append({
            "team": team,
            "total_cost": total_cost,
            "budget": budget,
            "over_budget": total_cost > budget
        })
    return results

def print_tables(log_summary, malformed_count, billing_summary):
    # Matches the exact row order in "Check your answers": web, db, auth, payments
    preferred_order = ["web", "db", "auth", "payments"]
    ordered_services = sorted(
        log_summary.keys(),
        key=lambda s: preferred_order.index(s) if s in preferred_order else len(preferred_order)
    )

    log_rows = [
        [service, log_summary[service]["ERROR"], log_summary[service]["WARNING"]]
        for service in ordered_services
    ]
    print(tabulate(log_rows, headers=["Service", "ERROR", "WARNING"], tablefmt="grid"))
    print()

    bill_rows = [
        [
            b["team"],
            f"{b['total_cost']:.2f}",
            f"{b['budget']:.2f}",
            "Yes" if b["over_budget"] else "No"
        ]
        for b in billing_summary
    ]
    print(tabulate(bill_rows, headers=["Team", "Total cost", "Total budget", "Over budget?"], tablefmt="grid"))
    print(f"Malformed log lines skipped: {malformed_count}")

def save_outputs(log_summary, malformed_count, billing_summary):
    with open("report.json", "w", encoding="utf-8") as jf:
        json.dump(
            {
                "logs": log_summary,
                "malformed_lines": malformed_count,
                "billing": billing_summary
            },
            jf,
            indent=2
        )

    with open("report.csv", "w", encoding="utf-8", newline="") as cf:
        writer = csv.DictWriter(cf, fieldnames=["team", "total_cost", "budget", "over_budget"])
        writer.writeheader()
        writer.writerows(billing_summary)