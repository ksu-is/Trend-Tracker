# TrendTracker — Project Roadmap

## Project Goal
Develop a Python application that analyzes social media engagement using likes, comments, shares, and post dates.

## Sprint 1 — Planning and Research
- [x] Select and submit project idea
- [x] Create GitHub repository
- [x] Create and commit README.md
- [x] Evaluate an existing social media analytics Python project
- [x] Successfully run the example analytics dashboard

## Sprint 2 — Python Development
- [x] Create a Python module to load CSV data
- [x] Calculate total engagement for each post
- [x] Calculate engagement rates using impressions
- [x] Identify top-performing posts
- [x] Create charts for social media performance
- [x] Develop a basic Streamlit dashboard
- [x] Test application features and fix errors
- [x] Make at least six significant code commits

## Progress Log
- Began Sprint 2 and created the project roadmap.
- Created and tested data_loader.py using three sample social media posts.
- Created engagement.py to calculate total engagement. Tested all three posts and confirmed the calculations were correct.
- Added an engagement rate calculation to engagement.py. The function uses total engagement and impressions to calculate percentages and avoids dividing by zero. Tested the function on three sample posts and confirmed the results.
- Created ranking.py to rank social media posts by engagement rate. Tested the program using three sample posts and successfully identified P003 as the best-performing post with a 13.56% engagement rate.
- Created visuals.py using Matplotlib to generate a bar chart comparing likes and a line chart showing engagement rates over time. Successfully ran the program and generated both charts in the charts folder.
- Created app.py using Streamlit to combine CSV loading, engagement calculations, post rankings, and visualizations into one dashboard. Successfully launched the application locally and verified the summary statistics and best-performing post.
- Completed testing of the TrendTracker application. Verified that the dashboard displays correct engagement statistics, post rankings, and charts. Successfully uploaded a CSV file, tested missing-column validation, and confirmed that the program handles zero impressions without crashing. Completed six significant coding changes during Sprint 2.

## Reference Project
https://github.com/VedantMahalle/social-media-analytics

The reference project was evaluated during Sprint 1. TrendTracker will use an original Python implementation.