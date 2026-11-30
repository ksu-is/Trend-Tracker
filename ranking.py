
from data_loader import load_data
from engagement import calculate_engagement_rate


def rank_posts(posts):
    """Rank social media posts by engagement rate."""

    # Calculate engagement statistics for each post
    results = calculate_engagement_rate(posts)

    # Sort posts from highest to lowest engagement rate
    ranked = results.sort_values(
        by=["engagement_rate", "total_engagement"],
        ascending=[False, False]
    )

    # Reset row numbers after sorting
    return ranked.reset_index(drop=True)


# Test the ranking function
if __name__ == "__main__":
    posts = load_data("sample_posts.csv")

    ranked_posts = rank_posts(posts)

    # Display posts ranked by performance
    print("\nPosts Ranked by Engagement Rate:")
    print(
        ranked_posts[
            ["post_id", "total_engagement", "engagement_rate"]
        ].to_string(index=False)
    )

    # Identify the best-performing post
    if not ranked_posts.empty:
        best_post = ranked_posts.iloc[0]
        print(
            "\nBest-Performing Post:",
            best_post["post_id"]
        )
