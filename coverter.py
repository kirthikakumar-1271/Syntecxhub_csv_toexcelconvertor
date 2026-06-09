import pandas as pd
import argparse
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def clean_data(df):
    """
    Clean and normalize data
    """

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Fill missing values
    df = df.fillna("N/A")

    # Standardize column names
    df.columns = [col.strip().lower().replace(" ", "_")
                  for col in df.columns]

    # Rename columns
    rename_dict = {
        "fullname": "name",
        "phone_number": "phone"
    }

    df = df.rename(columns=rename_dict)

    return df


def parse_dates(df):
    """
    Parse date columns automatically
    """

    for col in df.columns:
        try:
            df[col] = pd.to_datetime(df[col])
        except:
            pass

    return df


def csv_to_excel(input_file, output_file):

    try:
        logging.info(f"Reading file: {input_file}")

        df = pd.read_csv(input_file)

        df = clean_data(df)
        df = parse_dates(df)

        df.to_excel(output_file, index=False)

        logging.info(f"Excel file saved: {output_file}")

        print(f"✓ Successfully converted to {output_file}")

    except FileNotFoundError:
        logging.error("Input file not found")
        print("Error: CSV file not found")

    except pd.errors.EmptyDataError:
        logging.error("CSV file is empty")
        print("Error: CSV file is empty")

    except Exception as e:
        logging.error(str(e))
        print(f"Unexpected Error: {e}")


def main():

    parser = argparse.ArgumentParser(
        description="CSV to Excel Converter"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Input CSV file path"
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Output Excel file path"
    )

    args = parser.parse_args()

    csv_to_excel(args.input, args.output)


if __name__ == "__main__":
    main()