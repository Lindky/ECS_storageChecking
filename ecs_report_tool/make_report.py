#!/usr/bin/env python3

"""
Generate an interactive HTML report from an ECS/S3 project size CSV.

Expected input CSV columns:
    Project_Path, Total_Objects, Total_Size

Example:
    python make_report.py
    python make_report.py --input s3_project_size_report.csv --output ecs_project_size_review.html
"""

import argparse
import json
from pathlib import Path

import pandas as pd


def main():
    parser = argparse.ArgumentParser(description="Generate ECS project review HTML report.")
    parser.add_argument(
        "--input",
        default="s3_project_size_report.csv",
        help="Input CSV file from ECS/S3 size report.",
    )
    parser.add_argument(
        "--template",
        default="template.html",
        help="HTML template file.",
    )
    parser.add_argument(
        "--output",
        default="ecs_project_size_review.html",
        help="Output HTML file.",
    )
    args = parser.parse_args()

    input_csv = Path(args.input)
    template_file = Path(args.template)
    output_html = Path(args.output)

    if not input_csv.exists():
        raise FileNotFoundError(f"Input CSV not found: {input_csv}")

    if not template_file.exists():
        raise FileNotFoundError(f"Template file not found: {template_file}")

    df = pd.read_csv(input_csv)

    required_cols = ["Project_Path", "Total_Objects", "Total_Size"]
    missing = [col for col in required_cols if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns in CSV: {missing}")

    # Keep only the columns needed by the HTML report.
    records = df[required_cols].fillna("").to_dict(orient="records")
    data_json = json.dumps(records, ensure_ascii=False)

    html = template_file.read_text(encoding="utf-8")
    html = html.replace("__PROJECT_DATA__", data_json)

    output_html.write_text(html, encoding="utf-8")
    print(f"HTML report created: {output_html}")


if __name__ == "__main__":
    main()
