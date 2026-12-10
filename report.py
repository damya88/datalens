import os
from datetime import datetime


def generate_report(column, results):
    # Format the analysis results into a readable report
    lines = [
        "DATALENS - DATA ANALYSIS REPORT",
        "=" * 35,
        "",
        f"Column analyzed: {column}",
        f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "",
        "STATISTICAL RESULTS",
        "-" * 25,
        f"Number of values: {results['count']}",
        f"Mean: {results['mean']:.2f}",
        f"Median: {results['median']:.2f}",
        f"Minimum: {results['minimum']:.2f}",
        f"Maximum: {results['maximum']:.2f}",
        f"Range: {results['range']:.2f}",
        f"Variance: {results['variance']:.2f}",
        f"Standard deviation: {results['standard_deviation']:.2f}",
        "",
        "Generated with DataLens"
    ]

    return "\n".join(lines)


def save_report(report_content):
    # Create the reports folder if it doesn't exist yet
    os.makedirs("reports", exist_ok=True)

    filename = datetime.now().strftime("report_%Y%m%d_%H%M%S.txt")
    file_path = os.path.join("reports", filename)

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(report_content)

    return file_path