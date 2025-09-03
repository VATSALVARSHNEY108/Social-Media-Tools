import pandas as pd
import random
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json


def generate_analytics_report(platform, date_range):
    """Generate comprehensive analytics report"""

    # Simulate analytics data based on platform and date range
    base_metrics = {
        "Instagram": {"followers": 12567, "engagement_rate": 4.2, "reach": 45670, "impressions": 89340},
        "Facebook": {"followers": 8934, "engagement_rate": 2.8, "reach": 23450, "impressions": 56780},
        "Twitter": {"followers": 5432, "engagement_rate": 3.1, "reach": 18900, "impressions": 34560},
        "LinkedIn": {"followers": 3456, "engagement_rate": 5.7, "reach": 12340, "impressions": 23450},
        "All Platforms": {"followers": 30389, "engagement_rate": 3.95, "reach": 100360, "impressions": 204130}
    }

    metrics = base_metrics.get(platform, base_metrics["All Platforms"])

    # Add date range multipliers
    date_multipliers = {
        "Last 7 days": 0.8,
        "Last 30 days": 1.0,
        "Last 90 days": 2.5
    }

    multiplier = date_multipliers.get(date_range, 1.0)

    # Apply multiplier and add some randomness
    for key in ["reach", "impressions"]:
        metrics[key] = int(metrics[key] * multiplier * (0.8 + random.random() * 0.4))

    # Generate historical data for charts
    days = {"Last 7 days": 7, "Last 30 days": 30, "Last 90 days": 90}.get(date_range, 30)

    historical_data = []
    base_engagement = metrics["engagement_rate"]

    for i in range(days):
        date = datetime.now() - timedelta(days=days - i - 1)
        daily_engagement = base_engagement * (0.7 + random.random() * 0.6)
        daily_reach = metrics["reach"] // days * (0.5 + random.random())

        historical_data.append({
            "date": date.strftime("%Y-%m-%d"),
            "engagement_rate": round(daily_engagement, 2),
            "reach": int(daily_reach),
            "impressions": int(daily_reach * 1.8),
            "followers_gained": random.randint(5, 25)
        })

    metrics["historical_data"] = historical_data

    return metrics


def create_engagement_chart(analytics_data):
    """Create engagement rate chart"""

    df = pd.DataFrame(analytics_data["historical_data"])

    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Engagement Rate Over Time', 'Reach & Impressions',
                        'Daily Follower Growth', 'Performance Summary'),
        specs=[[{"secondary_y": False}, {"secondary_y": True}],
               [{"secondary_y": False}, {"type": "indicator"}]]
    )

    # Engagement rate line chart
    fig.add_trace(
        go.Scatter(x=df['date'], y=df['engagement_rate'],
                   mode='lines+markers', name='Engagement Rate',
                   line=dict(color='#FF6B6B', width=3)),
        row=1, col=1
    )

    # Reach and impressions
    fig.add_trace(
        go.Scatter(x=df['date'], y=df['reach'],
                   mode='lines', name='Reach', line=dict(color='#4ECDC4')),
        row=1, col=2
    )
    fig.add_trace(
        go.Scatter(x=df['date'], y=df['impressions'],
                   mode='lines', name='Impressions', line=dict(color='#45B7D1')),
        row=1, col=2
    )

    # Follower growth bar chart
    fig.add_trace(
        go.Bar(x=df['date'], y=df['followers_gained'],
               name='New Followers', marker_color='#96CEB4'),
        row=2, col=1
    )

    # Performance indicator
    avg_engagement = df['engagement_rate'].mean()
    fig.add_trace(
        go.Indicator(
            mode="gauge+number+delta",
            value=avg_engagement,
            delta={'reference': 3.0},
            gauge={'axis': {'range': [None, 10]},
                   'bar': {'color': "darkblue"},
                   'steps': [{'range': [0, 2], 'color': "lightgray"},
                             {'range': [2, 4], 'color': "gray"},
                             {'range': [4, 6], 'color': "lightgreen"},
                             {'range': [6, 10], 'color': "green"}],
                   'threshold': {'line': {'color': "red", 'width': 4},
                                 'thickness': 0.75, 'value': 5}},
            title={'text': "Avg Engagement Rate"}),
        row=2, col=2
    )

    fig.update_layout(height=600, showlegend=True,
                      title_text="Social Media Analytics Dashboard")

    return fig


def analyze_competitors(competitors, metrics):
    """Analyze competitor performance"""

    competitor_data = []

    for competitor in competitors:
        # Simulate competitor data
        data = {
            "Competitor": competitor,
            "Followers": random.randint(5000, 50000),
            "Engagement Rate": round(random.uniform(1.5, 6.5), 2),
            "Posts per Week": random.randint(3, 21),
            "Avg Likes per Post": random.randint(100, 2000),
            "Avg Comments per Post": random.randint(10, 200),
            "Growth Rate (%)": round(random.uniform(-2.5, 15.0), 1)
        }
        competitor_data.append(data)

    return pd.DataFrame(competitor_data)


def create_competitor_comparison_chart(competitor_data):
    """Create competitor comparison visualization"""

    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Follower Count Comparison', 'Engagement Rate Comparison',
                        'Posting Frequency', 'Growth Rate'),
        specs=[[{"type": "bar"}, {"type": "bar"}],
               [{"type": "bar"}, {"type": "bar"}]]
    )

    # Follower count comparison
    fig.add_trace(
        go.Bar(x=competitor_data['Competitor'], y=competitor_data['Followers'],
               marker_color='#FF6B6B', name='Followers'),
        row=1, col=1
    )

    # Engagement rate comparison
    fig.add_trace(
        go.Bar(x=competitor_data['Competitor'], y=competitor_data['Engagement Rate'],
               marker_color='#4ECDC4', name='Engagement Rate'),
        row=1, col=2
    )

    # Posting frequency
    fig.add_trace(
        go.Bar(x=competitor_data['Competitor'], y=competitor_data['Posts per Week'],
               marker_color='#45B7D1', name='Posts per Week'),
        row=2, col=1
    )

    # Growth rate
    colors = ['red' if x < 0 else 'green' for x in competitor_data['Growth Rate']]
    fig.add_trace(
        go.Bar(x=competitor_data['Competitor'], y=competitor_data['Growth Rate'],
               marker_color=colors, name='Growth Rate'),
        row=2, col=2
    )

    fig.update_layout(height=600, showlegend=False,
                      title_text="Competitor Analysis Dashboard")

    return fig


def track_hashtag_performance(hashtag_list, tracking_period):
    """Track hashtag performance over time"""

    hashtags = [h.strip() for h in hashtag_list.split() if h.startswith('#')]

    performance_data = []

    for hashtag in hashtags:
        # Simulate hashtag performance data
        current_volume = random.randint(1000, 100000)
        previous_volume = int(current_volume * (0.7 + random.random() * 0.6))
        change_percent = ((current_volume - previous_volume) / previous_volume) * 100

        performance_data.append({
            "Hashtag": hashtag,
            "Current Volume": current_volume,
            "Previous Period": previous_volume,
            "Change (%)": round(change_percent, 1),
            "Trend": "📈" if change_percent > 0 else "📉",
            "Difficulty Score": random.randint(1, 10),
            "Engagement Rate": round(random.uniform(0.5, 5.0), 2)
        })

    return pd.DataFrame(performance_data)


def create_hashtag_performance_chart(hashtag_performance):
    """Create hashtag performance visualization"""

    fig = px.scatter(hashtag_performance,
                     x='Current Volume', y='Engagement Rate',
                     size='Difficulty Score', color='Change (%)',
                     hover_data=['Hashtag'],
                     title="Hashtag Performance Analysis",
                     labels={'Current Volume': 'Current Volume (mentions)',
                             'Engagement Rate': 'Engagement Rate (%)',
                             'Change (%)': 'Volume Change (%)'},
                     color_continuous_scale='RdYlGn')

    fig.update_layout(height=500)

    return fig


def analyze_audience_demographics(platform):
    """Analyze audience demographics"""

    # Platform-specific demographic patterns
    demographic_patterns = {
        "Instagram": {
            "age_distribution": {"18-24": 28, "25-34": 35, "35-44": 20, "45-54": 12, "55+": 5},
            "gender_distribution": {"Female": 57, "Male": 41, "Other": 2},
            "top_locations": {"United States": 45, "United Kingdom": 12, "Canada": 8, "Australia": 6, "Germany": 5}
        },
        "Facebook": {
            "age_distribution": {"18-24": 15, "25-34": 25, "35-44": 25, "45-54": 20, "55+": 15},
            "gender_distribution": {"Female": 53, "Male": 45, "Other": 2},
            "top_locations": {"United States": 40, "United Kingdom": 10, "India": 8, "Brazil": 6, "Canada": 6}
        },
        "Twitter": {
            "age_distribution": {"18-24": 20, "25-34": 30, "35-44": 25, "45-54": 15, "55+": 10},
            "gender_distribution": {"Male": 56, "Female": 42, "Other": 2},
            "top_locations": {"United States": 50, "United Kingdom": 15, "Canada": 8, "Japan": 5, "Germany": 4}
        },
        "LinkedIn": {
            "age_distribution": {"18-24": 10, "25-34": 40, "35-44": 30, "45-54": 15, "55+": 5},
            "gender_distribution": {"Male": 52, "Female": 46, "Other": 2},
            "top_locations": {"United States": 35, "United Kingdom": 12, "India": 10, "Canada": 8, "Germany": 6}
        }
    }

    # Add some randomness to make data more realistic
    base_demographics = demographic_patterns.get(platform, demographic_patterns["Instagram"])

    # Slightly randomize the percentages while keeping totals consistent
    for category in base_demographics:
        total = sum(base_demographics[category].values())
        for key in base_demographics[category]:
            variation = random.uniform(-2, 2)  # ±2% variation
            base_demographics[category][key] = max(1, base_demographics[category][key] + variation)

        # Normalize to maintain total
        current_total = sum(base_demographics[category].values())
        for key in base_demographics[category]:
            base_demographics[category][key] = round(
                (base_demographics[category][key] / current_total) * total, 1
            )

    return base_demographics


def calculate_engagement_metrics(total_followers, total_likes, total_comments, total_shares, num_posts):
    """Calculate comprehensive engagement metrics"""

    if num_posts == 0:
        return {"error": "Number of posts cannot be zero"}

    # Calculate averages per post
    avg_likes = total_likes / num_posts
    avg_comments = total_comments / num_posts
    avg_shares = total_shares / num_posts

    # Calculate engagement rate
    total_engagements = total_likes + total_comments + total_shares
    engagement_rate = (total_engagements / (total_followers * num_posts)) * 100

    # Calculate individual rates
    like_rate = (total_likes / (total_followers * num_posts)) * 100
    comment_rate = (total_comments / (total_followers * num_posts)) * 100
    share_rate = (total_shares / (total_followers * num_posts)) * 100

    # Calculate ratios
    comments_to_likes_ratio = (total_comments / max(total_likes, 1)) * 100
    shares_to_likes_ratio = (total_shares / max(total_likes, 1)) * 100

    return {
        "engagement_rate": engagement_rate,
        "like_rate": like_rate,
        "comment_rate": comment_rate,
        "share_rate": share_rate,
        "avg_likes": avg_likes,
        "avg_comments": avg_comments,
        "avg_shares": avg_shares,
        "total_engagements": total_engagements,
        "comments_to_likes_ratio": comments_to_likes_ratio,
        "shares_to_likes_ratio": shares_to_likes_ratio
    }


def assess_engagement_quality(engagement_rate):
    """Assess the quality of engagement rate"""

    if engagement_rate >= 6.0:
        return "Excellent - Very high engagement"
    elif engagement_rate >= 3.0:
        return "Good - Above average engagement"
    elif engagement_rate >= 1.0:
        return "Average - Typical engagement rate"
    elif engagement_rate >= 0.5:
        return "Below Average - Needs improvement"
    else:
        return "Poor - Significant improvement needed"


def calculate_social_media_roi(ad_spend, content_creation_cost, management_cost,
                               revenue_generated, leads_generated, lead_value):
    """Calculate social media return on investment"""

    # Calculate total investment
    total_investment = ad_spend + content_creation_cost + management_cost

    # Calculate total return
    revenue_from_leads = leads_generated * lead_value
    total_return = revenue_generated + revenue_from_leads

    # Calculate ROI
    if total_investment > 0:
        roi_percentage = ((total_return - total_investment) / total_investment) * 100
    else:
        roi_percentage = 0

    # Calculate additional metrics
    cost_per_lead = total_investment / max(leads_generated, 1)
    revenue_per_dollar_spent = total_return / max(total_investment, 1)
    net_profit = total_return - total_investment

    return {
        "total_investment": total_investment,
        "total_return": total_return,
        "net_profit": net_profit,
        "roi_percentage": roi_percentage,
        "cost_per_lead": cost_per_lead,
        "revenue_per_dollar_spent": revenue_per_dollar_spent,
        "leads_generated": leads_generated,
        "revenue_from_leads": revenue_from_leads,
        "direct_revenue": revenue_generated,
        "roi_assessment": assess_roi_quality(roi_percentage)
    }


def assess_roi_quality(roi_percentage):
    """Assess ROI quality"""

    if roi_percentage >= 300:
        return "Outstanding - Exceptional returns"
    elif roi_percentage >= 200:
        return "Excellent - Very strong returns"
    elif roi_percentage >= 100:
        return "Good - Positive returns above investment"
    elif roi_percentage >= 50:
        return "Moderate - Decent returns"
    elif roi_percentage >= 0:
        return "Break-even - Covering costs"
    else:
        return "Negative - Investment exceeds returns"


def generate_performance_insights(analytics_data):
    """Generate actionable insights from analytics data"""

    insights = []

    # Engagement rate insights
    engagement_rate = analytics_data.get("engagement_rate", 0)
    if engagement_rate < 2.0:
        insights.append({
            "category": "Engagement",
            "priority": "High",
            "insight": "Low engagement rate detected",
            "recommendation": "Focus on creating more interactive content, use polls, questions, and calls-to-action",
            "expected_impact": "20-40% improvement in engagement"
        })

    # Reach insights
    reach = analytics_data.get("reach", 0)
    followers = analytics_data.get("followers", 1)
    reach_rate = (reach / followers) * 100 if followers > 0 else 0

    if reach_rate < 20:
        insights.append({
            "category": "Reach",
            "priority": "Medium",
            "insight": "Low reach rate compared to follower count",
            "recommendation": "Post at optimal times, use relevant hashtags, and encourage shares",
            "expected_impact": "15-30% improvement in reach"
        })

    # Growth insights
    if "historical_data" in analytics_data:
        df = pd.DataFrame(analytics_data["historical_data"])
        avg_growth = df["followers_gained"].mean()

        if avg_growth < 10:
            insights.append({
                "category": "Growth",
                "priority": "Medium",
                "insight": "Slow follower growth rate",
                "recommendation": "Implement follower acquisition strategies like collaborations and contests",
                "expected_impact": "50-100% improvement in follower growth"
            })

    # Content frequency insights
    insights.append({
        "category": "Content Strategy",
        "priority": "Low",
        "insight": "Consistent posting maintains engagement",
        "recommendation": "Maintain regular posting schedule and vary content types",
        "expected_impact": "10-20% improvement in overall metrics"
    })

    return insights


def create_performance_report(analytics_data, insights):
    """Create comprehensive performance report"""

    report = {
        "report_generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "summary": {
            "total_followers": analytics_data.get("followers", 0),
            "engagement_rate": f"{analytics_data.get('engagement_rate', 0):.2f}%",
            "total_reach": analytics_data.get("reach", 0),
            "total_impressions": analytics_data.get("impressions", 0)
        },
        "key_insights": insights,
        "recommendations": {
            "immediate_actions": [
                "Review and optimize posting times",
                "Analyze top-performing content for patterns",
                "Increase use of interactive content features"
            ],
            "long_term_strategies": [
                "Develop content series for consistent engagement",
                "Build partnerships with complementary accounts",
                "Invest in paid promotion for top-performing organic content"
            ]
        },
        "next_review_date": (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
    }

    return report
