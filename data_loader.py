import pandas as pd

# Columns needed for the social media dataset
REQUIRED_COLUMNS = [
    "post_id", "post_date", "caption",
    "likes", "comments", "shares", "impressions"
]


def load_data(file_path):
    """Load social media data from a CSV file."""

    # Read the CSV file using pandas
    data = pd.read_csv(file_path)

    # Make column names consistent
    data.columns = data.columns.str.strip().str.lower()

    # Check whether any required columns are missing
    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in data.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    print("Social media data loaded successfully!")
    return data


# Test the function using our sample data
if __name__ == "__main__":
    posts = load_data("sample_posts.csv")
    print(posts.head())
