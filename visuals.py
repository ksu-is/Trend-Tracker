
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

from data_loader import load_data
from engagement import calculate_engagement_rate


def create_charts(posts):
    """Create charts showing social media performance."""

    # Calculate engagement statistics
    results = calculate_engagement_rate(posts)

    # Create a folder to save the charts
    chart_folder = Path("charts")
    chart_folder.mkdir(exist_ok=True)

    # Chart 1: Likes for each social media post
    fig, ax = plt.subplots()

    ax.bar(results["post_id"], results["likes"])
    ax.set_title("Likes by Social Media Post")
    ax.set_xlabel("Post ID")
    ax.set_ylabel("Number of Likes")

    fig.tight_layout()
    fig.savefig(chart_folder / "likes_by_post.png")
    plt.close(fig)

    # Chart 2: Engagement rate over time
    results["post_date"] = pd.to_datetime(
        results["post_date"]
    )

    results = results.sort_values("post_date")

    fig, ax = plt.subplots()

    ax.plot(
        results["post_date"],
        results["engagement_rate"],
        marker="o"
    )

    ax.set_title("Engagement Rate Over Time")
    ax.set_xlabel("Post Date")
    ax.set_ylabel("Engagement Rate (%)")

    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(
        chart_folder / "engagement_over_time.png"
    )
    plt.close(fig)

    print("Charts created successfully!")
    print("Charts saved in the charts folder.")


# Test the visualization functions
if __name__ == "__main__":
    posts = load_data("sample_posts.csv")
    create_charts(posts)
