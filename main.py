from dataset import load_dataset, get_numeric_columns, extract_column_data
from data_statistics import analyze_data
from report import generate_report, save_report


def display_results(results):
    print("\nAnalysis results")
    print("-------------------------")
    print(f"Number of values: {results['count']}")
    print(f"Mean: {results['mean']:.2f}")
    print(f"Median: {results['median']:.2f}")
    print(f"Minimum: {results['minimum']:.2f}")
    print(f"Maximum: {results['maximum']:.2f}")
    print(f"Range: {results['range']:.2f}")
    print(f"Variance: {results['variance']:.2f}")
    print(f"Standard deviation: {results['standard_deviation']:.2f}")


def main():
    print("==============================")
    print("         DATALENS")
    print("   Simple Statistical Tool")
    print("==============================")

    file_path = "data/students.csv"

    try:
        # Load the dataset and identify the columns we can analyze
        headers, rows = load_dataset(file_path)
        numeric_columns = get_numeric_columns(headers, rows)

        if not numeric_columns:
            print("No numerical columns were found")
            return

        print("\nDataset loaded successfully")
        print(f"Number of rows: {len(rows)}")

        print("\nAvailable numerical columns")

        for index, column in enumerate(numeric_columns, start=1):
            print(f"{index}. {column}")

        choice = input("\nChoose a column to analyze: ")

        if not choice.isdigit():
            print("Please enter a valid number")
            return

        choice = int(choice)

        if choice < 1 or choice > len(numeric_columns):
            print("Invalid choice")
            return

        selected_column = numeric_columns[choice - 1]

        # Extract the selected values and calculate their statistics
        numbers = extract_column_data(selected_column, rows)
        results = analyze_data(numbers)

        display_results(results)

        # Save the results so they can be reviewed later
        report_content = generate_report(selected_column, results)
        report_path = save_report(report_content)

        print("\nReport generated successfully")
        print(f"Saved to: {report_path}")

    except FileNotFoundError:
        print("The dataset file could not be found")

    except (ValueError, KeyError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()