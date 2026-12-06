# Laborator: funcții, metode și importuri pe web
# Student: Boboc Tatiana

import argparse
import csv
from datetime import datetime
import webtools
from webtools import DEFAULT_HEADERS, get_title, security_headers


if __name__ == "__main__":
    # Exercițiul 48: Argumente din linia de comandă
    parser = argparse.ArgumentParser(
        description="Generare raport site web."
    )
    parser.add_argument(
        "url",
        nargs="?",
        default="https://cybercor.org",
        help="URL-ul țintă",
    )
    args = parser.parse_args()

    target_url = args.url

    print("--- Exercițiul 47 (Constanta DEFAULT_HEADERS) ---")
    print("DEFAULT_HEADERS importat:", DEFAULT_HEADERS)

    print("\n--- Exercițiul 49 (Raport CSV) ---")
    paths_to_check = ["/", "/robots.txt", "/sitemap.xml"]
    results = webtools.check_paths(target_url, paths_to_check)

    with open("report.csv", "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["path", "status", "checked_at"])
        now_str = datetime.now().isoformat()
        for path, status in results.items():
            writer.writerow([path, status, now_str])
    print("Raportul CSV a fost creat în report.csv")

    print("\n--- Exercițiul 50 (Proiect Final) ---")
    webtools.site_report(target_url)
