#!/usr/bin/env python3

import argparse
import pandas as pd
import re


def size_to_gib(size):
    size = str(size).strip()
    m = re.match(r"([\d.]+)\s*([KMGTPE]?i?B)", size, re.I)
    if not m:
        return 0.0

    value = float(m.group(1))
    unit = m.group(2).lower()

    factors = {
        "b": 1 / 1024**3,
        "kib": 1 / 1024**2,
        "mib": 1 / 1024,
        "gib": 1,
        "tib": 1024,
        "pib": 1024**2,
    }

    return value * factors.get(unit, 0)


def gib_to_text(gib):
    if gib >= 1024:
        return f"{gib / 1024:.2f} TiB"
    return f"{gib:.1f} GiB"


def parent_path(path):
    path = str(path).rstrip("/")
    return "/".join(path.split("/")[:-1]) + "/"


def main():
    parser = argparse.ArgumentParser(description="Merge sample-level ECS report rows by parent folder.")
    parser.add_argument("-i", "--input", default="s3_project_size_report.csv")
    parser.add_argument("-o", "--output", default="s3_project_size_report_merged.csv")
    parser.add_argument("-n", "--min-children", type=int, default=5)
    args = parser.parse_args()

    df = pd.read_csv(args.input)

    df["Parent_Path"] = df["Project_Path"].apply(parent_path)
    df["Size_GiB"] = df["Total_Size"].apply(size_to_gib)
    df["Total_Objects"] = pd.to_numeric(df["Total_Objects"], errors="coerce").fillna(0).astype(int)

    parent_counts = df.groupby("Parent_Path")["Project_Path"].count()

    df["Final_Project_Path"] = df.apply(
        lambda row: row["Parent_Path"]
        if parent_counts[row["Parent_Path"]] >= args.min_children
        else row["Project_Path"],
        axis=1,
    )

    merged = (
        df.groupby("Final_Project_Path", as_index=False)
        .agg(
            Total_Objects=("Total_Objects", "sum"),
            Size_GiB=("Size_GiB", "sum"),
        )
    )

    merged["Total_Size"] = merged["Size_GiB"].apply(gib_to_text)
    merged = merged.rename(columns={"Final_Project_Path": "Project_Path"})
    merged = merged[["Project_Path", "Total_Objects", "Total_Size"]]

    merged.to_csv(args.output, index=False)
    print(f"Saved merged report to: {args.output}")


if __name__ == "__main__":
    main()
