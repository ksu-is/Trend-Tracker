
import streamlit as st
import pandas as pd

from data_loader import load_data
from ranking import rank_posts


# Set up the dashboard
st.set_page_config(
    page_title="TrendTracker",
    page_icon="📊",
    layout="wide"
)

st.title("📊 TrendTracker")
st.subheader("Social Media Engagement Analyzer")

st.write(
    "Analyze social media posts, compare engagement, "
    "and identify your best-performing content."
)

# Allow users to upload their own CSV data
uploaded_file = st.file_uploader(
    "Upload your social media CSV file",
    type=["csv"]
)

# Use sample data if no file is uploaded
try:
    if uploaded_file is not None:
        posts = load_data(uploaded_file)
        st.success("Your CSV file was uploaded!")
    else:
        posts = load_data("sample_posts.csv")
        st.info("Using sample social media data.")

    # Calculate engagement and rank posts
    results = rank_posts(posts)

    if results.empty:
        st.warning("The dataset contains no posts.")
        st.stop()

except Exception as error:
    st.error(f"Could not load or analyze data: {error}")
    st.stop()


# Display summary statistics
st.header("Engagement Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Posts", len(results))
col2.metric("Total Likes", int(results["likes"].sum()))
col3.metric(
    "Average Engagement Rate",
    f"{results['engagement_rate'].mean():.2f}%"
)


# Identify the best-performing post
st.header("🏆 Best-Performing Post")

best_post = results.iloc[0]

st.success(
    f"Post {best_post['post_id']} has the highest "
    f"engagement rate of {best_post['engagement_rate']:.2f}%"
)


# Display ranked posts
st.header("Post Performance Rankings")

st.dataframe(
    results[
        [
            "post_id",
            "caption",
            "likes",
            "comments",
            "shares",
            "total_engagement",
            "engagement_rate"
        ]
    ],
    use_container_width=True
)


# Display engagement charts
st.header("Engagement Visualizations")

st.subheader("Likes by Post")

st.bar_chart(
    results.set_index("post_id")["likes"]
)

st.subheader("Engagement Rate Over Time")

chart_data = results[
    ["post_date", "engagement_rate"]
].copy()

chart_data["post_date"] = pd.to_datetime(
    chart_data["post_date"]
)

chart_data = chart_data.sort_values("post_date")
chart_data = chart_data.set_index("post_date")

st.line_chart(chart_data["engagement_rate"])


st.caption("TrendTracker — Python Social Media Analytics")
