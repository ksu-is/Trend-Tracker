
from data_loader import load_data


def calculate_total_engagement(posts):
    """Calculate total engagement for each social media post."""

    # Create a copy so the original data stays unchanged
    results = posts.copy()

    # Add likes, comments, and shares for each post
    results["total_engagement"] = (
        results["likes"] +
        results["comments"] +
        results["shares"]
    )

    return results


# Test the engagement calculation
if __name__ == "__main__":
    posts = load_data("sample_posts.csv")
    results = calculate_total_engagement(posts)

    # Display post IDs and their total engagement
    print(
        results[["post_id", "total_engagement"]]
        .to_string(index=False)
    )
