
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


def calculate_engagement_rate(posts):
    """Calculate engagement rate for each post."""

    # Calculate total engagement first
    results = calculate_total_engagement(posts)

    # Start with 0% engagement for every post
    results["engagement_rate"] = 0.0

    # Only calculate rates when impressions are above zero
    valid = results["impressions"] > 0

    # Calculate engagement rate as a percentage
    results.loc[valid, "engagement_rate"] = (
        results.loc[valid, "total_engagement"] /
        results.loc[valid, "impressions"] * 100
    ).round(2)

    return results


# Test both engagement calculations
if __name__ == "__main__":
    posts = load_data("sample_posts.csv")

    results = calculate_engagement_rate(posts)

    print(
        results[
            ["post_id", "total_engagement", "engagement_rate"]
        ].to_string(index=False)
    )
