import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
import cv2
import numpy as np
import qrcode
import hashlib
import base64
import json
import datetime
import re
import random
import requests
from wordcloud import WordCloud
import io
from textblob import TextBlob
from utils.image_tools import *
from utils.text_tools import *
from utils.video_tools import *
from utils.analytics_tools import *
from utils.ai_tools import *
from utils.misc_tools import *

# Page configuration
st.set_page_config(
    page_title="Social Media Tools Platform",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Main title
st.title("🚀 All-in-One Social Media Tools Platform")
st.markdown("### 100+ Professional Tools Across 12 Categories")
st.markdown("---")

# Sidebar navigation
st.sidebar.title("🧭 Navigation")
categories = [
    "🎨 Content Creation & Design",
    "🎬 Video & Reel Tools",
    "🖼️ Image Tools",
    "📝 Text & Caption Tools",
    "⏰ Scheduling & Automation",
    "📊 Analytics & Insights",
    "🔗 Link & Bio Tools",
    "🔍 Research & Trend Tools",
    "🏢 Branding & Social Proof",
    "💬 Engagement & Community",
    "🛠️ Miscellaneous Tools",
    "🤖 AI-Powered Tools"
]

selected_category = st.sidebar.selectbox("Select Category", categories)

# Category 1: Content Creation & Design Tools
if selected_category == "🎨 Content Creation & Design":
    st.header("🎨 Content Creation & Design Tools")

    col1, col2 = st.columns(2)

    with col1:
        # Logo Maker
        with st.expander("🏷️ Logo Maker", expanded=True):
            st.subheader("Create Custom Logos")
            logo_text = st.text_input("Logo Text", "Your Brand")
            logo_color = st.color_picker("Logo Color", "#FF4B4B")
            logo_size = st.slider("Logo Size", 100, 500, 200)

            if st.button("Generate Logo"):
                logo_img = create_logo(logo_text, logo_color, logo_size)
                st.image(logo_img, caption="Generated Logo")

                # Download button
                img_buffer = io.BytesIO()
                logo_img.save(img_buffer, format='PNG')
                st.download_button(
                    label="Download Logo",
                    data=img_buffer.getvalue(),
                    file_name=f"logo_{logo_text}.png",
                    mime="image/png"
                )

        # Banner Creator
        with st.expander("🎯 Banner Creator"):
            st.subheader("Social Media Banner Creator")
            banner_text = st.text_input("Banner Text", "Welcome to Our Page!")
            banner_platform = st.selectbox("Platform", ["Facebook", "Twitter", "LinkedIn", "Instagram"])
            banner_template = st.selectbox("Template", ["Modern", "Classic", "Minimalist", "Bold"])

            if st.button("Create Banner"):
                banner_img = create_banner(banner_text, banner_platform, banner_template)
                st.image(banner_img, caption="Generated Banner")

                img_buffer = io.BytesIO()
                banner_img.save(img_buffer, format='PNG')
                st.download_button(
                    label="Download Banner",
                    data=img_buffer.getvalue(),
                    file_name=f"banner_{banner_platform}.png",
                    mime="image/png"
                )

        # Infographic Creator
        with st.expander("📊 Infographic Creator"):
            st.subheader("Data Visualization Infographics")
            infographic_title = st.text_input("Infographic Title", "Market Statistics")

            # Data input
            st.write("Enter your data:")
            data_labels = st.text_area("Labels (one per line)", "Product A\nProduct B\nProduct C")
            data_values = st.text_area("Values (one per line)", "35\n25\n40")

            if st.button("Generate Infographic"):
                labels = data_labels.strip().split('\n')
                values = [float(v) for v in data_values.strip().split('\n')]
                infographic_img = create_infographic(infographic_title, labels, values)
                st.image(infographic_img, caption="Generated Infographic")

    with col2:
        # Poster Generator
        with st.expander("📋 Poster Generator", expanded=True):
            st.subheader("Event & Promotional Posters")
            poster_title = st.text_input("Poster Title", "Special Event")
            poster_subtitle = st.text_input("Subtitle", "Join us for an amazing experience!")
            poster_date = st.date_input("Event Date", datetime.date.today())
            poster_style = st.selectbox("Style", ["Professional", "Creative", "Minimalist", "Vibrant"])

            if st.button("Generate Poster"):
                poster_img = create_poster(poster_title, poster_subtitle, str(poster_date), poster_style)
                st.image(poster_img, caption="Generated Poster")

        # Quote Card Generator
        with st.expander("💭 Quote Card Generator"):
            st.subheader("Inspirational Quote Cards")
            quote_text = st.text_area("Quote", "The only way to do great work is to love what you do.")
            quote_author = st.text_input("Author", "Steve Jobs")
            quote_bg_color = st.color_picker("Background Color", "#1E1E1E")

            if st.button("Generate Quote Card"):
                quote_img = create_quote_card(quote_text, quote_author, quote_bg_color)
                st.image(quote_img, caption="Generated Quote Card")

        # Thumbnail Maker
        with st.expander("🖼️ YouTube Thumbnail Maker"):
            st.subheader("Eye-catching Video Thumbnails")
            thumb_title = st.text_input("Video Title", "Amazing Content!")
            thumb_subtitle = st.text_input("Subtitle (optional)", "")
            thumb_style = st.selectbox("Thumbnail Style", ["Gaming", "Tech", "Lifestyle", "Business", "Education"])

            if st.button("Generate Thumbnail"):
                thumbnail_img = create_thumbnail(thumb_title, thumb_subtitle, thumb_style)
                st.image(thumbnail_img, caption="Generated Thumbnail")

# Category 2: Video & Reel Tools
elif selected_category == "🎬 Video & Reel Tools":
    st.header("🎬 Video & Reel Tools")

    col1, col2 = st.columns(2)

    with col1:
        # Video Intro/Outro Maker
        with st.expander("🎬 Video Intro/Outro Maker", expanded=True):
            st.subheader("Create Video Intros & Outros")
            intro_text = st.text_input("Brand/Channel Name", "Your Channel")
            intro_tagline = st.text_input("Tagline", "Subscribe for more content!")
            intro_duration = st.slider("Duration (seconds)", 3, 10, 5)
            intro_style = st.selectbox("Style", ["Modern", "Classic", "Gaming", "Tech"])

            if st.button("Generate Intro"):
                intro_specs = generate_video_intro_specs(intro_text, intro_tagline, intro_duration, intro_style)
                st.json(intro_specs)
                st.success("Video intro specifications generated! Use with video editing software.")

        # Subtitle Generator
        with st.expander("📝 Subtitle Generator"):
            st.subheader("Auto-Generate Video Subtitles")
            video_transcript = st.text_area("Video Transcript", "Enter your video script here...")
            subtitle_style = st.selectbox("Subtitle Style", ["Standard", "Bold", "Highlighted", "Minimal"])

            if st.button("Generate Subtitles"):
                subtitles = generate_subtitles(video_transcript, subtitle_style)
                st.text_area("Generated Subtitles (SRT Format)", subtitles, height=200)

                st.download_button(
                    label="Download SRT File",
                    data=subtitles,
                    file_name="subtitles.srt",
                    mime="text/plain"
                )

        # Video Effects Generator
        with st.expander("✨ Video Effects Generator"):
            st.subheader("Create Video Effect Presets")
            effect_type = st.selectbox("Effect Type", ["Transitions", "Filters", "Overlays", "Color Grading"])
            effect_intensity = st.slider("Effect Intensity", 1, 10, 5)

            if st.button("Generate Effect Preset"):
                effect_preset = generate_video_effects(effect_type, effect_intensity)
                st.json(effect_preset)

    with col2:
        # Video Compressor
        with st.expander("🗜️ Video Compressor", expanded=True):
            st.subheader("Video Compression Settings")
            original_size = st.number_input("Original Size (MB)", min_value=1, value=100)
            target_quality = st.selectbox("Target Quality", ["High", "Medium", "Low", "Web Optimized"])
            output_format = st.selectbox("Output Format", ["MP4", "WebM", "AVI", "MOV"])

            if st.button("Calculate Compression"):
                compression_info = calculate_video_compression(original_size, target_quality, output_format)
                st.json(compression_info)

        # Video Analytics
        with st.expander("📊 Video Performance Analyzer"):
            st.subheader("Analyze Video Metrics")
            views = st.number_input("Total Views", min_value=0, value=1000)
            likes = st.number_input("Total Likes", min_value=0, value=50)
            comments = st.number_input("Total Comments", min_value=0, value=10)
            shares = st.number_input("Total Shares", min_value=0, value=5)

            if st.button("Analyze Performance"):
                analysis = analyze_video_performance(views, likes, comments, shares)

                col_a, col_b = st.columns(2)
                with col_a:
                    st.metric("Engagement Rate", f"{analysis['engagement_rate']:.2f}%")
                    st.metric("Like Rate", f"{analysis['like_rate']:.2f}%")

                with col_b:
                    st.metric("Comment Rate", f"{analysis['comment_rate']:.2f}%")
                    st.metric("Share Rate", f"{analysis['share_rate']:.2f}%")

# Category 3: Image Tools for Social Media
elif selected_category == "🖼️ Image Tools":
    st.header("🖼️ Image Tools for Social Media")

    col1, col2 = st.columns(2)

    with col1:
        # Photo Editor
        with st.expander("🎨 Photo Editor", expanded=True):
            st.subheader("Basic Photo Editing")
            uploaded_file = st.file_uploader("Upload Image", type=['png', 'jpg', 'jpeg'])

            if uploaded_file is not None:
                image = Image.open(uploaded_file)
                st.image(image, caption="Original Image", width=300)

                # Editing controls
                brightness = st.slider("Brightness", 0.5, 2.0, 1.0, 0.1)
                contrast = st.slider("Contrast", 0.5, 2.0, 1.0, 0.1)
                saturation = st.slider("Saturation", 0.0, 2.0, 1.0, 0.1)

                if st.button("Apply Edits"):
                    edited_image = edit_photo(image, brightness, contrast, saturation)
                    st.image(edited_image, caption="Edited Image", width=300)

                    # Download edited image
                    img_buffer = io.BytesIO()
                    edited_image.save(img_buffer, format='PNG')
                    st.download_button(
                        label="Download Edited Image",
                        data=img_buffer.getvalue(),
                        file_name="edited_image.png",
                        mime="image/png"
                    )

        # Background Remover
        with st.expander("🎭 Background Remover"):
            st.subheader("Remove Image Background")
            bg_upload = st.file_uploader("Upload Image for Background Removal", type=['png', 'jpg', 'jpeg'],
                                         key="bg_remover")

            if bg_upload is not None:
                bg_image = Image.open(bg_upload)
                st.image(bg_image, caption="Original", width=200)

                if st.button("Remove Background"):
                    # Simulate background removal (would need advanced ML models for real implementation)
                    processed_img = simulate_background_removal(bg_image)
                    st.image(processed_img, caption="Background Removed", width=200)
                    st.info(
                        "Note: This is a simulated effect. For production, integrate with AI background removal APIs.")

        # Collage Maker
        with st.expander("🖼️ Photo Collage Maker"):
            st.subheader("Create Photo Collages")
            num_photos = st.selectbox("Number of Photos", [2, 3, 4, 6, 9])
            collage_layout = st.selectbox("Layout", ["Grid", "Mosaic", "Story", "Timeline"])

            uploaded_files = st.file_uploader(
                f"Upload {num_photos} Images",
                type=['png', 'jpg', 'jpeg'],
                accept_multiple_files=True,
                key="collage_uploader"
            )

            if uploaded_files and len(uploaded_files) >= num_photos:
                if st.button("Create Collage"):
                    images = [Image.open(f) for f in uploaded_files[:num_photos]]
                    collage = create_photo_collage(images, collage_layout)
                    st.image(collage, caption="Generated Collage")

    with col2:
        # Meme Generator
        with st.expander("😂 Meme Generator", expanded=True):
            st.subheader("Create Viral Memes")
            meme_template = st.selectbox("Meme Template", [
                "Drake Pointing", "Distracted Boyfriend", "Woman Yelling at Cat",
                "Two Buttons", "This is Fine", "Galaxy Brain"
            ])
            top_text = st.text_input("Top Text", "When you see")
            bottom_text = st.text_input("Bottom Text", "A new meme template")

            if st.button("Generate Meme"):
                meme_img = create_meme(meme_template, top_text, bottom_text)
                st.image(meme_img, caption="Generated Meme")

        # Image Filters
        with st.expander("🌈 Image Filters & Effects"):
            st.subheader("Apply Instagram-style Filters")
            filter_upload = st.file_uploader("Upload Image for Filters", type=['png', 'jpg', 'jpeg'],
                                             key="filter_upload")

            if filter_upload is not None:
                filter_image = Image.open(filter_upload)
                st.image(filter_image, caption="Original", width=200)

                filter_type = st.selectbox("Filter Type", [
                    "Vintage", "Black & White", "Sepia", "Warm", "Cool", "High Contrast", "Soft"
                ])

                if st.button("Apply Filter"):
                    filtered_img = apply_image_filter(filter_image, filter_type)
                    st.image(filtered_img, caption=f"{filter_type} Filter", width=200)

        # Watermark Creator
        with st.expander("©️ Watermark Creator"):
            st.subheader("Add Watermarks to Images")
            watermark_upload = st.file_uploader("Upload Image for Watermark", type=['png', 'jpg', 'jpeg'],
                                                key="watermark_upload")

            if watermark_upload is not None:
                watermark_image = Image.open(watermark_upload)
                st.image(watermark_image, caption="Original", width=200)

                watermark_text = st.text_input("Watermark Text", "© Your Brand 2025")
                watermark_position = st.selectbox("Position",
                                                  ["Bottom Right", "Bottom Left", "Top Right", "Top Left", "Center"])
                watermark_opacity = st.slider("Opacity", 0.1, 1.0, 0.7, 0.1)

                if st.button("Add Watermark"):
                    watermarked_img = add_watermark(watermark_image, watermark_text, watermark_position,
                                                    watermark_opacity)
                    st.image(watermarked_img, caption="Watermarked Image", width=200)

# Category 4: Text, Caption & Hashtag Tools
elif selected_category == "📝 Text & Caption Tools":
    st.header("📝 Text, Caption & Hashtag Tools")

    col1, col2 = st.columns(2)

    with col1:
        # Caption Generator
        with st.expander("📝 AI Caption Generator", expanded=True):
            st.subheader("Generate Engaging Captions")
            caption_topic = st.text_input("Topic/Theme", "Travel adventure")
            caption_tone = st.selectbox("Tone", ["Professional", "Casual", "Funny", "Inspirational", "Promotional"])
            caption_length = st.selectbox("Length",
                                          ["Short (1-2 sentences)", "Medium (3-4 sentences)", "Long (5+ sentences)"])
            include_hashtags = st.checkbox("Include hashtags", True)

            if st.button("Generate Caption"):
                caption = generate_social_caption(caption_topic, caption_tone, caption_length, include_hashtags)
                st.text_area("Generated Caption", caption, height=150)
                st.success("Caption generated successfully!")

        # Hashtag Research Tool
        with st.expander("🔍 Hashtag Research & Generator"):
            st.subheader("Find Trending Hashtags")
            hashtag_keyword = st.text_input("Keyword/Niche", "fitness")
            hashtag_count = st.slider("Number of hashtags", 5, 30, 15)
            hashtag_type = st.selectbox("Hashtag Type", ["Trending", "Niche-specific", "Long-tail", "Mixed"])

            if st.button("Research Hashtags"):
                hashtags = research_hashtags(hashtag_keyword, hashtag_count, hashtag_type)
                st.write("**Recommended Hashtags:**")
                hashtag_text = " ".join(hashtags)
                st.text_area("Copy these hashtags:", hashtag_text, height=100)

                # Hashtag analytics
                st.write("**Hashtag Analysis:**")
                analysis_data = analyze_hashtags(hashtags)
                df = pd.DataFrame(analysis_data)
                st.dataframe(df)

        # Bio Generator
        with st.expander("👤 Social Media Bio Generator"):
            st.subheader("Create Compelling Bios")
            bio_name = st.text_input("Name/Brand", "John Doe")
            bio_profession = st.text_input("Profession/Industry", "Digital Marketer")
            bio_interests = st.text_input("Interests (comma-separated)", "Travel, Photography, Tech")
            bio_platform = st.selectbox("Platform", ["Instagram", "Twitter", "LinkedIn", "TikTok"])

            if st.button("Generate Bio"):
                bio = generate_social_bio(bio_name, bio_profession, bio_interests, bio_platform)
                st.text_area("Generated Bio", bio, height=100)

    with col2:
        # Text Formatter
        with st.expander("🔤 Text Formatter & Styler", expanded=True):
            st.subheader("Format Text for Social Media")
            input_text = st.text_area("Enter your text", "Your amazing content here!")

            format_options = st.multiselect("Formatting Options", [
                "Bold", "Italic", "Strikethrough", "Underline", "Small Caps", "Reverse Text"
            ])

            if st.button("Format Text"):
                formatted_text = format_social_text(input_text, format_options)
                st.text_area("Formatted Text", formatted_text, height=100)

        # Quote Creator
        with st.expander("💭 Inspirational Quote Generator"):
            st.subheader("Generate Motivational Quotes")
            quote_category = st.selectbox("Quote Category", [
                "Success", "Motivation", "Life", "Business", "Love", "Friendship", "Wisdom"
            ])

            if st.button("Generate Quote"):
                quote, author = generate_inspirational_quote(quote_category)
                st.markdown(f"### \"{quote}\"")
                st.markdown(f"**— {author}**")

        # Emoji Finder
        with st.expander("😀 Emoji Finder & Suggester"):
            st.subheader("Find Perfect Emojis")
            emoji_context = st.text_input("Context/Mood", "celebration party")

            if st.button("Find Emojis"):
                emojis = find_relevant_emojis(emoji_context)
                st.write("**Suggested Emojis:**")
                st.markdown(" ".join(emojis))

                # Emoji meanings
                st.write("**Emoji Meanings:**")
                for emoji in emojis[:5]:  # Show first 5
                    meaning = get_emoji_meaning(emoji)
                    st.write(f"{emoji} - {meaning}")

        # Content Calendar Helper
        with st.expander("📅 Content Calendar Helper"):
            st.subheader("Plan Your Content")
            content_type = st.selectbox("Content Type", [
                "Educational", "Promotional", "Behind-the-scenes", "User-generated", "Trending"
            ])
            posting_frequency = st.selectbox("Posting Frequency", ["Daily", "3x/week", "Weekly", "Bi-weekly"])

            if st.button("Generate Content Ideas"):
                ideas = generate_content_ideas(content_type, posting_frequency)
                st.write("**Content Ideas for Next 7 Days:**")
                for i, idea in enumerate(ideas, 1):
                    st.write(f"{i}. {idea}")

# Category 5: Scheduling & Automation Tools
elif selected_category == "⏰ Scheduling & Automation":
    st.header("⏰ Scheduling & Automation Tools")

    col1, col2 = st.columns(2)

    with col1:
        # Post Scheduler
        with st.expander("📅 Post Scheduler", expanded=True):
            st.subheader("Schedule Your Social Media Posts")

            # Post details
            post_content = st.text_area("Post Content", "Your amazing post content here!")
            post_platform = st.multiselect("Platforms", ["Instagram", "Facebook", "Twitter", "LinkedIn", "TikTok"])

            # Scheduling
            schedule_date = st.date_input("Schedule Date", datetime.date.today())
            schedule_time = st.time_input("Schedule Time", datetime.time(9, 0))

            # Media upload
            post_media = st.file_uploader("Upload Media (optional)", type=['png', 'jpg', 'jpeg', 'mp4'])

            if st.button("Schedule Post"):
                schedule_info = create_post_schedule(post_content, post_platform, schedule_date, schedule_time,
                                                     post_media)
                st.json(schedule_info)
                st.success("Post scheduled successfully!")

        # Auto-Responder Setup
        with st.expander("🤖 Auto-Responder Setup"):
            st.subheader("Automated Response System")

            trigger_keywords = st.text_area("Trigger Keywords (one per line)", "hello\nhi\ninfo\nhelp")
            response_message = st.text_area("Auto Response", "Thank you for reaching out! We'll get back to you soon.")
            response_delay = st.slider("Response Delay (minutes)", 0, 60, 5)

            platforms_autorespond = st.multiselect("Enable for Platforms",
                                                   ["Instagram DM", "Facebook Messenger", "Twitter DM"])

            if st.button("Setup Auto-Responder"):
                autoresponder_config = setup_autoresponder(trigger_keywords, response_message, response_delay,
                                                           platforms_autorespond)
                st.json(autoresponder_config)
                st.success("Auto-responder configured!")

        # Content Calendar
        with st.expander("📊 Content Calendar Manager"):
            st.subheader("Manage Your Content Calendar")

            # Calendar view
            calendar_month = st.selectbox("Month", list(range(1, 13)), index=datetime.date.today().month - 1)
            calendar_year = st.number_input("Year", min_value=2024, value=datetime.date.today().year)

            if st.button("Generate Calendar"):
                calendar_data = generate_content_calendar(calendar_month, calendar_year)
                st.dataframe(calendar_data)

    with col2:
        # Workflow Builder
        with st.expander("⚙️ Workflow Builder", expanded=True):
            st.subheader("Create Automation Workflows")

            workflow_name = st.text_input("Workflow Name", "New Follower Welcome")

            # Trigger setup
            st.write("**Trigger:**")
            trigger_type = st.selectbox("When this happens", [
                "New follower", "New comment", "Post published", "Mention received", "DM received"
            ])

            # Action setup
            st.write("**Action:**")
            action_type = st.selectbox("Do this", [
                "Send welcome message", "Like and comment", "Follow back", "Add to list", "Send email"
            ])

            action_content = st.text_area("Action Content", "Welcome to our community! Thanks for following us!")

            if st.button("Create Workflow"):
                workflow = create_automation_workflow(workflow_name, trigger_type, action_type, action_content)
                st.json(workflow)
                st.success("Workflow created successfully!")

        # Posting Queue Manager
        with st.expander("📋 Posting Queue Manager"):
            st.subheader("Manage Your Post Queue")

            # Show current queue (simulated)
            queue_data = get_posting_queue()
            st.write("**Current Queue:**")
            st.dataframe(queue_data)

            # Queue controls
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                if st.button("Pause Queue"):
                    st.info("Queue paused")
            with col_b:
                if st.button("Resume Queue"):
                    st.success("Queue resumed")
            with col_c:
                if st.button("Clear Queue"):
                    st.warning("Queue cleared")

        # Best Time Analyzer
        with st.expander("⏰ Best Time to Post Analyzer"):
            st.subheader("Find Optimal Posting Times")

            platform_analyze = st.selectbox("Platform to Analyze", ["Instagram", "Facebook", "Twitter", "LinkedIn"])
            audience_timezone = st.selectbox("Audience Timezone", ["EST", "PST", "GMT", "CST"])

            if st.button("Analyze Best Times"):
                best_times = analyze_best_posting_times(platform_analyze, audience_timezone)

                # Display results
                st.write("**Recommended Posting Times:**")
                for day, times in best_times.items():
                    st.write(f"**{day}:** {', '.join(times)}")

                # Visualization
                fig = create_posting_times_chart(best_times)
                st.plotly_chart(fig)

# Category 6: Analytics & Insights Tools
elif selected_category == "📊 Analytics & Insights":
    st.header("📊 Analytics & Insights Tools")

    col1, col2 = st.columns(2)

    with col1:
        # Social Media Analytics Dashboard
        with st.expander("📈 Social Media Analytics Dashboard", expanded=True):
            st.subheader("Comprehensive Analytics Overview")

            # Platform selection
            analytics_platform = st.selectbox("Select Platform",
                                              ["Instagram", "Facebook", "Twitter", "LinkedIn", "All Platforms"])
            date_range = st.selectbox("Date Range", ["Last 7 days", "Last 30 days", "Last 90 days", "Custom"])

            if date_range == "Custom":
                start_date = st.date_input("Start Date")
                end_date = st.date_input("End Date")

            if st.button("Generate Analytics Report"):
                analytics_data = generate_analytics_report(analytics_platform, date_range)

                # Key metrics
                col_a, col_b, col_c, col_d = st.columns(4)
                with col_a:
                    st.metric("Total Followers", analytics_data['followers'], "+127")
                with col_b:
                    st.metric("Engagement Rate", f"{analytics_data['engagement_rate']}%", "+2.3%")
                with col_c:
                    st.metric("Reach", f"{analytics_data['reach']:,}", "+5.2k")
                with col_d:
                    st.metric("Impressions", f"{analytics_data['impressions']:,}", "+12.1k")

                # Charts
                fig = create_engagement_chart(analytics_data)
                st.plotly_chart(fig, use_container_width=True)

        # Competitor Analysis
        with st.expander("🔍 Competitor Analysis Tool"):
            st.subheader("Analyze Competitor Performance")

            competitor_handles = st.text_area("Competitor Handles (one per line)",
                                              "@competitor1\n@competitor2\n@competitor3")
            analysis_metrics = st.multiselect("Metrics to Analyze", [
                "Follower Growth", "Engagement Rate", "Post Frequency", "Content Types", "Hashtag Usage"
            ])

            if st.button("Analyze Competitors"):
                competitors = competitor_handles.strip().split('\n')
                competitor_data = analyze_competitors(competitors, analysis_metrics)

                # Display comparison table
                st.dataframe(competitor_data)

                # Visualization
                fig = create_competitor_comparison_chart(competitor_data)
                st.plotly_chart(fig, use_container_width=True)

        # Hashtag Performance Tracker
        with st.expander("📊 Hashtag Performance Tracker"):
            st.subheader("Track Hashtag Effectiveness")

            hashtag_list = st.text_area("Hashtags to Track", "#marketing #socialmedia #digital #brand")
            tracking_period = st.selectbox("Tracking Period", ["Last 7 days", "Last 30 days", "Last 90 days"])

            if st.button("Track Hashtag Performance"):
                hashtag_performance = track_hashtag_performance(hashtag_list, tracking_period)

                # Performance table
                st.dataframe(hashtag_performance)

                # Top performing hashtags chart
                fig = create_hashtag_performance_chart(hashtag_performance)
                st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Audience Demographics
        with st.expander("👥 Audience Demographics Analyzer", expanded=True):
            st.subheader("Understand Your Audience")

            demo_platform = st.selectbox("Platform for Demographics", ["Instagram", "Facebook", "Twitter", "LinkedIn"],
                                         key="demo_platform")

            if st.button("Analyze Demographics"):
                demographics = analyze_audience_demographics(demo_platform)

                # Age distribution
                fig_age = px.pie(
                    values=demographics['age_distribution'].values(),
                    names=demographics['age_distribution'].keys(),
                    title="Age Distribution"
                )
                st.plotly_chart(fig_age, use_container_width=True)

                # Gender distribution
                fig_gender = px.bar(
                    x=list(demographics['gender_distribution'].keys()),
                    y=list(demographics['gender_distribution'].values()),
                    title="Gender Distribution"
                )
                st.plotly_chart(fig_gender, use_container_width=True)

                # Location data
                st.write("**Top Locations:**")
                for location, percentage in demographics['top_locations'].items():
                    st.write(f"• {location}: {percentage}%")

        # Engagement Rate Calculator
        with st.expander("📈 Engagement Rate Calculator"):
            st.subheader("Calculate Engagement Metrics")

            total_followers = st.number_input("Total Followers", min_value=1, value=1000)
            total_likes = st.number_input("Total Likes (recent posts)", min_value=0, value=100)
            total_comments = st.number_input("Total Comments (recent posts)", min_value=0, value=20)
            total_shares = st.number_input("Total Shares (recent posts)", min_value=0, value=5)
            num_posts = st.number_input("Number of Posts", min_value=1, value=10)

            if st.button("Calculate Engagement"):
                engagement_metrics = calculate_engagement_metrics(
                    total_followers, total_likes, total_comments, total_shares, num_posts
                )

                col_a, col_b = st.columns(2)
                with col_a:
                    st.metric("Engagement Rate", f"{engagement_metrics['engagement_rate']:.2f}%")
                    st.metric("Average Likes per Post", f"{engagement_metrics['avg_likes']:.1f}")

                with col_b:
                    st.metric("Average Comments per Post", f"{engagement_metrics['avg_comments']:.1f}")
                    st.metric("Average Shares per Post", f"{engagement_metrics['avg_shares']:.1f}")

                # Engagement quality assessment
                quality = assess_engagement_quality(engagement_metrics['engagement_rate'])
                st.write(f"**Engagement Quality:** {quality}")

        # ROI Calculator
        with st.expander("💰 Social Media ROI Calculator"):
            st.subheader("Calculate Return on Investment")

            ad_spend = st.number_input("Ad Spend ($)", min_value=0.0, value=100.0)
            content_creation_cost = st.number_input("Content Creation Cost ($)", min_value=0.0, value=50.0)
            management_cost = st.number_input("Management Cost ($)", min_value=0.0, value=200.0)

            revenue_generated = st.number_input("Revenue Generated ($)", min_value=0.0, value=500.0)
            leads_generated = st.number_input("Leads Generated", min_value=0, value=20)
            lead_value = st.number_input("Average Lead Value ($)", min_value=0.0, value=25.0)

            if st.button("Calculate ROI"):
                roi_metrics = calculate_social_media_roi(
                    ad_spend, content_creation_cost, management_cost,
                    revenue_generated, leads_generated, lead_value
                )

                st.metric("ROI Percentage", f"{roi_metrics['roi_percentage']:.1f}%")
                st.metric("Total Investment", f"${roi_metrics['total_investment']:.2f}")
                st.metric("Total Return", f"${roi_metrics['total_return']:.2f}")
                st.metric("Net Profit", f"${roi_metrics['net_profit']:.2f}")

# Category 7: Link & Bio Tools
elif selected_category == "🔗 Link & Bio Tools":
    st.header("🔗 Link & Bio Tools")

    col1, col2 = st.columns(2)

    with col1:
        # URL Shortener
        with st.expander("🔗 URL Shortener", expanded=True):
            st.subheader("Shorten and Track Links")

            long_url = st.text_input("Enter URL to shorten", "https://example.com/very-long-url-here")
            custom_alias = st.text_input("Custom Alias (optional)", "")
            track_clicks = st.checkbox("Enable click tracking", True)

            if st.button("Shorten URL"):
                short_url_data = shorten_url(long_url, custom_alias, track_clicks)

                st.success("URL shortened successfully!")
                st.code(short_url_data['short_url'])

                col_a, col_b = st.columns(2)
                with col_a:
                    st.write(f"**Original:** {short_url_data['original_url']}")
                    st.write(f"**Shortened:** {short_url_data['short_url']}")

                with col_b:
                    st.write(f"**Created:** {short_url_data['created_date']}")
                    st.write(f"**Tracking:** {'Enabled' if track_clicks else 'Disabled'}")

        # Bio Link Creator
        with st.expander("📋 Bio Link Page Creator"):
            st.subheader("Create Link-in-Bio Page")

            bio_title = st.text_input("Page Title", "My Links")
            bio_description = st.text_area("Description", "Find all my important links here!")

            # Links section
            st.write("**Add Links:**")
            num_links = st.number_input("Number of links", min_value=1, max_value=10, value=3)

            links_data = []
            for i in range(num_links):
                col_a, col_b = st.columns(2)
                with col_a:
                    link_title = st.text_input(f"Link {i + 1} Title", f"Link {i + 1}", key=f"link_title_{i}")
                with col_b:
                    link_url = st.text_input(f"Link {i + 1} URL", "https://example.com", key=f"link_url_{i}")

                if link_title and link_url:
                    links_data.append({"title": link_title, "url": link_url})

            if st.button("Generate Bio Page"):
                bio_page = create_bio_link_page(bio_title, bio_description, links_data)
                st.success("Bio page created!")
                st.json(bio_page)

        # QR Code Generator
        with st.expander("📱 QR Code Generator"):
            st.subheader("Generate QR Codes")

            qr_data = st.text_input("Data to encode", "https://yourwebsite.com")
            qr_size = st.selectbox("QR Code Size", ["Small (200x200)", "Medium (400x400)", "Large (600x600)"])
            qr_color = st.color_picker("QR Code Color", "#000000")
            qr_bg_color = st.color_picker("Background Color", "#FFFFFF")

            if st.button("Generate QR Code"):
                qr_image = generate_qr_code(qr_data, qr_size, qr_color, qr_bg_color)
                st.image(qr_image, caption="Generated QR Code", width=300)

                # Download QR code
                img_buffer = io.BytesIO()
                qr_image.save(img_buffer, format='PNG')
                st.download_button(
                    label="Download QR Code",
                    data=img_buffer.getvalue(),
                    file_name="qr_code.png",
                    mime="image/png"
                )

    with col2:
        # Link Analytics
        with st.expander("📊 Link Analytics Dashboard", expanded=True):
            st.subheader("Track Link Performance")

            # Sample analytics data
            link_to_analyze = st.selectbox("Select Link", ["short.ly/abc123", "short.ly/xyz789", "short.ly/def456"])

            if st.button("Load Analytics"):
                analytics = get_link_analytics(link_to_analyze)

                # Key metrics
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.metric("Total Clicks", analytics['total_clicks'])
                with col_b:
                    st.metric("Unique Clicks", analytics['unique_clicks'])
                with col_c:
                    st.metric("CTR", f"{analytics['ctr']}%")

                # Charts
                fig = create_link_analytics_chart(analytics)
                st.plotly_chart(fig, use_container_width=True)

                # Geographic data
                st.write("**Top Countries:**")
                for country, clicks in analytics['top_countries'].items():
                    st.write(f"• {country}: {clicks} clicks")

        # Social Media Link Optimizer
        with st.expander("🎯 Link Optimizer for Social Media"):
            st.subheader("Optimize Links for Each Platform")

            original_link = st.text_input("Original Link", "https://yourblog.com/amazing-article")

            platforms = st.multiselect("Target Platforms", ["Instagram", "Facebook", "Twitter", "LinkedIn", "TikTok"])

            if st.button("Optimize Links"):
                optimized_links = optimize_links_for_platforms(original_link, platforms)

                st.write("**Optimized Links:**")
                for platform, link_data in optimized_links.items():
                    st.write(f"**{platform}:**")
                    st.code(link_data['optimized_url'])
                    st.write(f"Recommended format: {link_data['format_tip']}")
                    st.write("---")

        # Link Retargeting Setup
        with st.expander("🎯 Link Retargeting Setup"):
            st.subheader("Setup Retargeting Pixels")

            campaign_name = st.text_input("Campaign Name", "Blog Readers Retargeting")
            target_url = st.text_input("Target URL", "https://yourblog.com")

            retargeting_platforms = st.multiselect("Retargeting Platforms", [
                "Facebook Pixel", "Google Analytics", "Twitter Pixel", "LinkedIn Insight"
            ])

            if st.button("Setup Retargeting"):
                retargeting_config = setup_link_retargeting(campaign_name, target_url, retargeting_platforms)

                st.success("Retargeting setup completed!")
                st.json(retargeting_config)

        # UTM Parameter Builder
        with st.expander("🏷️ UTM Parameter Builder"):
            st.subheader("Build UTM Tracking Parameters")

            base_url = st.text_input("Base URL", "https://yourwebsite.com")
            utm_source = st.text_input("Source", "instagram")
            utm_medium = st.text_input("Medium", "social")
            utm_campaign = st.text_input("Campaign", "summer_sale")
            utm_term = st.text_input("Term (optional)", "")
            utm_content = st.text_input("Content (optional)", "")

            if st.button("Build UTM URL"):
                utm_url = build_utm_url(base_url, utm_source, utm_medium, utm_campaign, utm_term, utm_content)

                st.success("UTM URL generated!")
                st.code(utm_url)

                # Show parameter breakdown
                st.write("**Parameter Breakdown:**")
                st.write(f"• Source: {utm_source}")
                st.write(f"• Medium: {utm_medium}")
                st.write(f"• Campaign: {utm_campaign}")
                if utm_term:
                    st.write(f"• Term: {utm_term}")
                if utm_content:
                    st.write(f"• Content: {utm_content}")

# Category 8: Research & Trend Tools
elif selected_category == "🔍 Research & Trend Tools":
    st.header("🔍 Research & Trend Tools")

    col1, col2 = st.columns(2)

    with col1:
        # Trend Analysis Tool
        with st.expander("📈 Social Media Trend Analyzer", expanded=True):
            st.subheader("Discover Trending Topics")

            trend_platform = st.selectbox("Platform", ["Instagram", "Twitter", "TikTok", "YouTube", "All Platforms"])
            trend_category = st.selectbox("Category",
                                          ["General", "Tech", "Fashion", "Food", "Travel", "Business", "Entertainment"])
            trend_location = st.selectbox("Location",
                                          ["Global", "United States", "United Kingdom", "Canada", "Australia"])

            if st.button("Analyze Trends"):
                trends_data = analyze_social_trends(trend_platform, trend_category, trend_location)

                st.write("**Top Trending Topics:**")
                for i, trend in enumerate(trends_data['trending_topics'], 1):
                    st.write(f"{i}. #{trend['hashtag']} - {trend['volume']:,} mentions")

                # Trend visualization
                fig = create_trends_chart(trends_data)
                st.plotly_chart(fig, use_container_width=True)

                # Trend insights
                st.write("**Trend Insights:**")
                for insight in trends_data['insights']:
                    st.info(insight)

        # Hashtag Trend Tracker
        with st.expander("🏷️ Hashtag Trend Tracker"):
            st.subheader("Track Hashtag Popularity Over Time")

            hashtags_to_track = st.text_area("Hashtags to track (one per line)",
                                             "#marketing\n#socialmedia\n#digitalmarketing")
            tracking_timeframe = st.selectbox("Timeframe",
                                              ["Last 24 hours", "Last 7 days", "Last 30 days", "Last 90 days"])

            if st.button("Track Hashtag Trends"):
                hashtag_trends = track_hashtag_trends(hashtags_to_track, tracking_timeframe)

                # Trend chart
                fig = create_hashtag_trends_chart(hashtag_trends)
                st.plotly_chart(fig, use_container_width=True)

                # Trend summary
                st.write("**Trend Summary:**")
                for hashtag, data in hashtag_trends.items():
                    trend_direction = "📈" if data['trend'] == 'up' else "📉" if data['trend'] == 'down' else "➡️"
                    st.write(
                        f"{trend_direction} {hashtag}: {data['current_volume']:,} mentions ({data['change']:+.1f}%)")

        # Competitor Content Analysis
        with st.expander("🔍 Competitor Content Analysis"):
            st.subheader("Analyze Competitor Content Strategy")

            competitor_username = st.text_input("Competitor Username", "@competitor")
            analysis_period = st.selectbox("Analysis Period", ["Last 7 days", "Last 30 days", "Last 90 days"])
            content_types = st.multiselect("Content Types to Analyze", [
                "Posts", "Stories", "Reels", "Videos", "Carousels"
            ])

            if st.button("Analyze Competitor"):
                competitor_analysis = analyze_competitor_content(competitor_username, analysis_period, content_types)

                # Content breakdown
                fig = px.pie(
                    values=list(competitor_analysis['content_breakdown'].values()),
                    names=list(competitor_analysis['content_breakdown'].keys()),
                    title="Content Type Distribution"
                )
                st.plotly_chart(fig, use_container_width=True)

                # Performance metrics
                st.write("**Average Performance:**")
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.metric("Avg Likes", f"{competitor_analysis['avg_likes']:,}")
                with col_b:
                    st.metric("Avg Comments", f"{competitor_analysis['avg_comments']:,}")
                with col_c:
                    st.metric("Engagement Rate", f"{competitor_analysis['engagement_rate']:.2f}%")

    with col2:
        # Keyword Research Tool
        with st.expander("🔑 Social Media Keyword Research", expanded=True):
            st.subheader("Find Relevant Keywords & Phrases")

            seed_keyword = st.text_input("Seed Keyword", "digital marketing")
            keyword_platform = st.selectbox("Target Platform", ["Instagram", "Twitter", "LinkedIn", "YouTube"],
                                            key="keyword_platform")
            search_volume_min = st.number_input("Minimum Search Volume", min_value=0, value=100)

            if st.button("Research Keywords"):
                keyword_data = research_social_keywords(seed_keyword, keyword_platform, search_volume_min)

                # Keywords table
                st.write("**Related Keywords:**")
                df = pd.DataFrame(keyword_data['keywords'])
                st.dataframe(df)

                # Keyword difficulty chart
                fig = px.scatter(
                    df, x='search_volume', y='difficulty',
                    size='opportunity_score', hover_data=['keyword'],
                    title="Keyword Opportunity vs Difficulty"
                )
                st.plotly_chart(fig, use_container_width=True)

        # Viral Content Finder
        with st.expander("🔥 Viral Content Finder"):
            st.subheader("Discover Viral Content in Your Niche")

            niche = st.text_input("Niche/Industry", "fitness")
            viral_platform = st.selectbox("Platform", ["Instagram", "TikTok", "Twitter", "YouTube"],
                                          key="viral_platform")
            viral_timeframe = st.selectbox("Timeframe", ["Last 24 hours", "Last 7 days", "Last 30 days"])
            min_engagement = st.number_input("Minimum Engagement", min_value=1000, value=10000)

            if st.button("Find Viral Content"):
                viral_content = find_viral_content(niche, viral_platform, viral_timeframe, min_engagement)

                st.write("**Viral Content Examples:**")
                for content in viral_content['content_examples']:
                    with st.container():
                        col_a, col_b = st.columns([3, 1])
                        with col_a:
                            st.write(f"**{content['title']}**")
                            st.write(f"Content type: {content['type']}")
                            st.write(f"Caption: {content['caption'][:100]}...")
                        with col_b:
                            st.metric("Engagement", f"{content['engagement']:,}")
                        st.write("---")

        # Content Gap Analysis
        with st.expander("📊 Content Gap Analysis"):
            st.subheader("Find Content Opportunities")

            your_username = st.text_input("Your Username", "@youraccount")
            competitors_list = st.text_area("Competitors (one per line)", "@competitor1\n@competitor2\n@competitor3")

            if st.button("Analyze Content Gaps"):
                gap_analysis = analyze_content_gaps(your_username, competitors_list)

                # Gap opportunities
                st.write("**Content Gap Opportunities:**")
                for gap in gap_analysis['opportunities']:
                    st.write(f"🎯 **{gap['topic']}**")
                    st.write(f"   Competitor coverage: {gap['competitor_coverage']}%")
                    st.write(f"   Your coverage: {gap['your_coverage']}%")
                    st.write(f"   Opportunity score: {gap['opportunity_score']}/10")
                    st.write("---")

        # Influencer Research Tool
        with st.expander("👥 Influencer Research Tool"):
            st.subheader("Find Relevant Influencers")

            influencer_niche = st.text_input("Niche", "fitness")
            follower_range = st.selectbox("Follower Range", [
                "Nano (1K-10K)", "Micro (10K-100K)", "Mid-tier (100K-1M)", "Macro (1M+)"
            ])
            influencer_location = st.selectbox("Location", ["Any", "United States", "United Kingdom", "Canada"])

            if st.button("Find Influencers"):
                influencers = find_relevant_influencers(influencer_niche, follower_range, influencer_location)

                st.write("**Relevant Influencers:**")
                for influencer in influencers:
                    col_a, col_b, col_c = st.columns([2, 1, 1])
                    with col_a:
                        st.write(f"**@{influencer['username']}**")
                        st.write(f"{influencer['bio'][:80]}...")
                    with col_b:
                        st.metric("Followers", f"{influencer['followers']:,}")
                    with col_c:
                        st.metric("Engagement", f"{influencer['engagement_rate']:.1f}%")
                    st.write("---")

# Category 9: Branding & Social Proof Tools
elif selected_category == "🏢 Branding & Social Proof":
    st.header("🏢 Branding & Social Proof Tools")

    col1, col2 = st.columns(2)

    with col1:
        # Brand Kit Creator
        with st.expander("🎨 Brand Kit Creator", expanded=True):
            st.subheader("Create Your Brand Identity Kit")

            brand_name = st.text_input("Brand Name", "Your Brand")
            brand_tagline = st.text_input("Tagline", "Making a difference")

            # Color palette
            st.write("**Brand Colors:**")
            primary_color = st.color_picker("Primary Color", "#FF4B4B")
            secondary_color = st.color_picker("Secondary Color", "#4B4BFF")
            accent_color = st.color_picker("Accent Color", "#4BFF4B")

            # Brand personality
            brand_personality = st.multiselect("Brand Personality", [
                "Professional", "Friendly", "Innovative", "Trustworthy", "Fun", "Luxurious", "Eco-friendly"
            ])

            brand_industry = st.selectbox("Industry", [
                "Technology", "Healthcare", "Finance", "Education", "Retail", "Food & Beverage", "Other"
            ])

            if st.button("Generate Brand Kit"):
                brand_kit = create_brand_kit(brand_name, brand_tagline, primary_color, secondary_color, accent_color,
                                             brand_personality, brand_industry)

                st.success("Brand kit created successfully!")

                # Display brand kit
                st.write("**Brand Identity:**")
                st.write(f"Name: {brand_kit['name']}")
                st.write(f"Tagline: {brand_kit['tagline']}")
                st.write(f"Industry: {brand_kit['industry']}")

                # Color palette display
                st.write("**Color Palette:**")
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.color_picker("Primary", primary_color, disabled=True, key="primary_display")
                with col_b:
                    st.color_picker("Secondary", secondary_color, disabled=True, key="secondary_display")
                with col_c:
                    st.color_picker("Accent", accent_color, disabled=True, key="accent_display")

                # Logo mockup
                logo_mockup = create_brand_logo_mockup(brand_name, primary_color)
                st.image(logo_mockup, caption="Logo Mockup", width=300)

        # Review Generator
        with st.expander("⭐ Review & Testimonial Generator"):
            st.subheader("Generate Authentic-Style Reviews")

            business_type = st.selectbox("Business Type", [
                "Restaurant", "E-commerce", "Software", "Service Provider", "Retail Store", "Online Course"
            ])

            review_tone = st.selectbox("Review Tone", ["Positive", "Very Positive", "Mixed", "Constructive"])
            review_length = st.selectbox("Review Length", ["Short", "Medium", "Detailed"])

            key_features = st.text_input("Key Features/Benefits", "great service, fast delivery, quality products")

            if st.button("Generate Review Template"):
                review_template = generate_review_template(business_type, review_tone, review_length, key_features)

                st.write("**Generated Review Template:**")
                st.text_area("Review Content", review_template, height=150)

                st.info(
                    "Note: Use this as inspiration for encouraging genuine customer reviews. Never create fake reviews.")

        # Brand Voice Generator
        with st.expander("🗣️ Brand Voice & Tone Generator"):
            st.subheader("Define Your Brand Voice")

            voice_personality = st.multiselect("Voice Personality Traits", [
                "Authoritative", "Friendly", "Professional", "Casual", "Humorous", "Empathetic", "Direct"
            ])

            target_audience = st.selectbox("Target Audience", [
                "Young Adults (18-25)", "Millennials (26-35)", "Gen X (36-50)", "Baby Boomers (50+)", "Businesses"
            ])

            communication_style = st.selectbox("Communication Style", [
                "Formal", "Conversational", "Technical", "Simple", "Educational", "Entertaining"
            ])

            if st.button("Generate Brand Voice Guide"):
                voice_guide = generate_brand_voice_guide(voice_personality, target_audience, communication_style)

                st.write("**Brand Voice Guide:**")
                st.json(voice_guide)

    with col2:
        # Social Proof Generator
        with st.expander("💪 Social Proof Generator", expanded=True):
            st.subheader("Create Social Proof Elements")

            proof_type = st.selectbox("Social Proof Type", [
                "Customer Count", "Success Stories", "Awards & Recognition", "Media Mentions", "Expert Endorsements"
            ])

            if proof_type == "Customer Count":
                customer_count = st.number_input("Number of Customers", min_value=1, value=1000)
                count_context = st.text_input("Context", "satisfied customers worldwide")

                if st.button("Generate Customer Count Proof"):
                    proof_text = generate_customer_count_proof(customer_count, count_context)
                    st.success(proof_text)

            elif proof_type == "Success Stories":
                success_metric = st.text_input("Success Metric", "increased sales by 150%")
                timeframe = st.text_input("Timeframe", "in just 3 months")

                if st.button("Generate Success Story"):
                    success_story = generate_success_story(success_metric, timeframe)
                    st.text_area("Success Story", success_story, height=100)

        # Brand Guidelines Generator
        with st.expander("📋 Brand Guidelines Generator"):
            st.subheader("Create Comprehensive Brand Guidelines")

            logo_usage = st.text_area("Logo Usage Rules", "Always maintain clear space equal to the height of the logo")
            color_guidelines = st.text_area("Color Usage Guidelines",
                                            "Primary color for main elements, secondary for accents")
            typography_rules = st.text_area("Typography Rules",
                                            "Use brand font for headers, clean sans-serif for body text")

            if st.button("Generate Brand Guidelines"):
                guidelines = create_brand_guidelines(logo_usage, color_guidelines, typography_rules)

                st.write("**Brand Guidelines Document:**")
                for section, content in guidelines.items():
                    st.write(f"**{section}:**")
                    st.write(content)
                    st.write("---")

        # Credibility Badge Creator
        with st.expander("🏆 Credibility Badge Creator"):
            st.subheader("Create Trust Badges")

            badge_type = st.selectbox("Badge Type", [
                "Years in Business", "Customer Satisfaction", "Money Back Guarantee",
                "Secure Payments", "Free Shipping", "24/7 Support"
            ])

            badge_value = st.text_input("Badge Value/Text", "5+ Years")
            badge_color_scheme = st.selectbox("Color Scheme",
                                              ["Green (Trust)", "Blue (Professional)", "Gold (Premium)"])

            if st.button("Create Credibility Badge"):
                badge_image = create_credibility_badge(badge_type, badge_value, badge_color_scheme)
                st.image(badge_image, caption="Generated Credibility Badge", width=200)

        # Press Release Generator
        with st.expander("📰 Press Release Generator"):
            st.subheader("Generate Press Release Template")

            company_name = st.text_input("Company Name", "Your Company")
            announcement_type = st.selectbox("Announcement Type", [
                "Product Launch", "Partnership", "Milestone Achievement", "Award", "Expansion"
            ])
            key_details = st.text_area("Key Details", "Brief description of the announcement")

            if st.button("Generate Press Release"):
                press_release = generate_press_release(company_name, announcement_type, key_details)

                st.write("**Press Release Template:**")
                st.text_area("Press Release Content", press_release, height=300)

                st.download_button(
                    label="Download Press Release",
                    data=press_release,
                    file_name="press_release.txt",
                    mime="text/plain"
                )

# Category 10: Engagement & Community Tools
elif selected_category == "💬 Engagement & Community":
    st.header("💬 Engagement & Community Tools")

    col1, col2 = st.columns(2)

    with col1:
        # Comment Manager
        with st.expander("💬 Comment Manager & Moderator", expanded=True):
            st.subheader("Manage Comments Efficiently")

            # Comment filtering
            filter_options = st.multiselect("Filter Comments by:", [
                "Keywords", "Sentiment", "Length", "User Type", "Engagement Level"
            ])

            if "Keywords" in filter_options:
                filter_keywords = st.text_input("Filter Keywords (comma-separated)", "spam, promotional, negative")

            if "Sentiment" in filter_options:
                sentiment_filter = st.selectbox("Sentiment Filter",
                                                ["Positive Only", "Negative Only", "Neutral Only", "All"])

            # Auto-response setup
            st.write("**Auto-Response Settings:**")
            auto_respond = st.checkbox("Enable auto-responses")

            if auto_respond:
                response_triggers = st.text_area("Response Triggers (one per line)", "thank you\ngreat post\nlove this")
                auto_response_text = st.text_input("Auto Response", "Thank you for your comment! 😊")

            if st.button("Apply Comment Management Settings"):
                comment_settings = setup_comment_management(filter_options, auto_respond)
                st.success("Comment management settings applied!")
                st.json(comment_settings)

        # Community Builder
        with st.expander("🏘️ Community Builder Tools"):
            st.subheader("Build Engaged Communities")

            community_type = st.selectbox("Community Type", [
                "Facebook Group", "Discord Server", "Telegram Group", "LinkedIn Group", "Reddit Community"
            ])

            community_topic = st.text_input("Community Topic/Niche", "Digital Marketing")
            community_rules = st.text_area("Community Rules", "1. Be respectful\n2. No spam\n3. Share valuable content")

            # Engagement strategies
            engagement_tactics = st.multiselect("Engagement Tactics", [
                "Daily Questions", "Weekly Challenges", "Member Spotlights", "Live Q&A Sessions", "Resource Sharing"
            ])

            if st.button("Generate Community Plan"):
                community_plan = create_community_plan(community_type, community_topic, community_rules,
                                                       engagement_tactics)

                st.write("**Community Building Plan:**")
                for section, content in community_plan.items():
                    st.write(f"**{section}:**")
                    if isinstance(content, list):
                        for item in content:
                            st.write(f"• {item}")
                    else:
                        st.write(content)
                    st.write("---")

        # Engagement Challenge Creator
        with st.expander("🎯 Engagement Challenge Creator"):
            st.subheader("Create Viral Challenges")

            challenge_type = st.selectbox("Challenge Type", [
                "Photo Challenge", "Video Challenge", "Question Challenge", "Story Challenge", "Hashtag Challenge"
            ])

            challenge_theme = st.text_input("Challenge Theme", "Behind the Scenes")
            challenge_duration = st.selectbox("Duration", ["3 days", "1 week", "2 weeks", "1 month"])

            prize_offered = st.checkbox("Offer Prize/Incentive")
            if prize_offered:
                prize_description = st.text_input("Prize Description", "Gift card worth $100")

            if st.button("Create Engagement Challenge"):
                challenge = create_engagement_challenge(challenge_type, challenge_theme, challenge_duration,
                                                        prize_offered)

                st.write("**Engagement Challenge:**")
                st.write(f"**Title:** {challenge['title']}")
                st.write(f"**Description:** {challenge['description']}")
                st.write(f"**Rules:** {challenge['rules']}")
                st.write(f"**Hashtag:** {challenge['hashtag']}")
                if prize_offered:
                    st.write(f"**Prize:** {challenge['prize']}")

    with col2:
        # DM Automation
        with st.expander("📨 DM Automation System", expanded=True):
            st.subheader("Automate Direct Messages")

            # Welcome message setup
            st.write("**Welcome Message Automation:**")
            welcome_enabled = st.checkbox("Send welcome message to new followers")

            if welcome_enabled:
                welcome_delay = st.slider("Delay after follow (hours)", 0, 24, 2)
                welcome_message = st.text_area("Welcome Message", "Thanks for following! Check out our latest content.")

            # Keyword responses
            st.write("**Keyword Auto-Responses:**")
            keyword_responses = {}
            num_keywords = st.number_input("Number of keyword responses", min_value=0, max_value=5, value=2)

            for i in range(num_keywords):
                col_a, col_b = st.columns(2)
                with col_a:
                    keyword = st.text_input(f"Keyword {i + 1}", f"info", key=f"dm_keyword_{i}")
                with col_b:
                    response = st.text_input(f"Response {i + 1}", f"Here's the info you requested!",
                                             key=f"dm_response_{i}")

                if keyword and response:
                    keyword_responses[keyword] = response

            if st.button("Setup DM Automation"):
                dm_automation = setup_dm_automation(welcome_enabled, keyword_responses)
                st.success("DM automation configured!")
                st.json(dm_automation)

        # Follower Analyzer
        with st.expander("👥 Follower Quality Analyzer"):
            st.subheader("Analyze Your Followers")

            account_username = st.text_input("Account Username", "@youraccount")
            analysis_type = st.selectbox("Analysis Type", [
                "Follower Quality", "Engagement Patterns", "Demographics", "Bot Detection"
            ])

            if st.button("Analyze Followers"):
                follower_analysis = analyze_followers(account_username, analysis_type)

                if analysis_type == "Follower Quality":
                    col_a, col_b, col_c = st.columns(3)
                    with col_a:
                        st.metric("Quality Score", f"{follower_analysis['quality_score']}/100")
                    with col_b:
                        st.metric("Real Followers", f"{follower_analysis['real_followers']}%")
                    with col_c:
                        st.metric("Engaged Followers", f"{follower_analysis['engaged_followers']}%")

                # Follower breakdown chart
                fig = create_follower_analysis_chart(follower_analysis)
                st.plotly_chart(fig, use_container_width=True)

        # Contest Manager
        with st.expander("🏆 Contest & Giveaway Manager"):
            st.subheader("Manage Contests and Giveaways")

            contest_type = st.selectbox("Contest Type", [
                "Like & Comment", "Tag Friends", "Share/Repost", "Photo Submission", "Video Submission"
            ])

            contest_prize = st.text_input("Prize", "iPhone 15 Pro")
            contest_duration = st.selectbox("Contest Duration", ["3 days", "1 week", "2 weeks", "1 month"])

            entry_requirements = st.multiselect("Entry Requirements", [
                "Follow account", "Like post", "Comment", "Tag friends", "Share story", "Use hashtag"
            ])

            if st.button("Create Contest"):
                contest = create_contest_giveaway(contest_type, contest_prize, contest_duration, entry_requirements)

                st.write("**Contest Details:**")
                st.write(f"**Prize:** {contest['prize']}")
                st.write(f"**Duration:** {contest['duration']}")
                st.write(f"**Requirements:** {', '.join(contest['requirements'])}")
                st.write(f"**Contest Post:** {contest['post_template']}")

        # Influencer Outreach
        with st.expander("📧 Influencer Outreach Manager"):
            st.subheader("Manage Influencer Collaborations")

            outreach_type = st.selectbox("Outreach Type", [
                "Product Collaboration", "Sponsored Post", "Brand Ambassador", "Event Invitation", "Content Exchange"
            ])

            brand_name = st.text_input("Brand Name", "Your Brand")
            collaboration_details = st.text_area("Collaboration Details",
                                                 "We'd love to collaborate with you on promoting our new product line.")

            compensation_type = st.selectbox("Compensation",
                                             ["Monetary", "Product/Service", "Exposure", "Revenue Share"])

            if st.button("Generate Outreach Template"):
                outreach_template = generate_influencer_outreach(outreach_type, brand_name, collaboration_details,
                                                                 compensation_type)

                st.write("**Outreach Message Template:**")
                st.text_area("Message Template", outreach_template, height=200)

                st.download_button(
                    label="Download Template",
                    data=outreach_template,
                    file_name="influencer_outreach.txt",
                    mime="text/plain"
                )

# Category 11: Miscellaneous Social Media Tools
elif selected_category == "🛠️ Miscellaneous Tools":
    st.header("🛠️ Miscellaneous Social Media Tools")

    col1, col2 = st.columns(2)

    with col1:
        # Password Generator
        with st.expander("🔐 Secure Password Generator", expanded=True):
            st.subheader("Generate Strong Passwords")

            password_length = st.slider("Password Length", 8, 32, 16)
            include_uppercase = st.checkbox("Include Uppercase Letters", True)
            include_lowercase = st.checkbox("Include Lowercase Letters", True)
            include_numbers = st.checkbox("Include Numbers", True)
            include_symbols = st.checkbox("Include Symbols", True)

            if st.button("Generate Password"):
                password = generate_secure_password(password_length, include_uppercase, include_lowercase,
                                                    include_numbers, include_symbols)

                st.code(password)

                # Password strength indicator
                strength = check_password_strength(password)
                st.write(f"**Password Strength:** {strength['level']}")
                st.progress(strength['score'] / 100)

                # Security tips
                st.write("**Security Tips:**")
                for tip in strength['tips']:
                    st.write(f"• {tip}")

        # Color Palette Generator
        with st.expander("🎨 Color Palette Generator"):
            st.subheader("Generate Brand Color Palettes")

            base_color = st.color_picker("Base Color", "#FF4B4B")
            palette_type = st.selectbox("Palette Type", [
                "Monochromatic", "Analogous", "Complementary", "Triadic", "Split-Complementary"
            ])

            num_colors = st.slider("Number of Colors", 3, 8, 5)

            if st.button("Generate Palette"):
                color_palette = generate_color_palette(base_color, palette_type, num_colors)

                st.write("**Generated Color Palette:**")
                cols = st.columns(len(color_palette))

                for i, color in enumerate(color_palette):
                    with cols[i]:
                        st.color_picker(f"Color {i + 1}", color, disabled=True, key=f"palette_color_{i}")
                        st.write(color)

                # Color harmony analysis
                harmony_analysis = analyze_color_harmony(color_palette)
                st.write("**Color Harmony Analysis:**")
                st.json(harmony_analysis)

        # Time Zone Converter
        with st.expander("🌍 Time Zone Converter"):
            st.subheader("Convert Posting Times Across Time Zones")

            original_time = st.time_input("Post Time", datetime.time(9, 0))
            original_timezone = st.selectbox("Your Time Zone", [
                "EST (Eastern)", "PST (Pacific)", "GMT (Greenwich)", "CET (Central European)",
                "IST (India)", "JST (Japan)", "AEST (Australia Eastern)"
            ])

            target_timezones = st.multiselect("Convert to Time Zones", [
                "EST (Eastern)", "PST (Pacific)", "GMT (Greenwich)", "CET (Central European)",
                "IST (India)", "JST (Japan)", "AEST (Australia Eastern)"
            ])

            if st.button("Convert Time Zones"):
                converted_times = convert_time_zones(original_time, original_timezone, target_timezones)

                st.write("**Converted Times:**")
                for timezone, time in converted_times.items():
                    st.write(f"**{timezone}:** {time}")

        # File Converter
        with st.expander("🔄 File Format Converter"):
            st.subheader("Convert Files for Social Media")

            uploaded_file = st.file_uploader("Upload File", type=['png', 'jpg', 'jpeg', 'gif', 'mp4', 'mov', 'avi'])

            if uploaded_file is not None:
                file_type = uploaded_file.type

                if file_type.startswith('image'):
                    output_format = st.selectbox("Output Format", ["PNG", "JPEG", "WebP", "GIF"])
                    quality = st.slider("Quality", 1, 100, 95)

                    if st.button("Convert Image"):
                        converted_image = convert_image_format(uploaded_file, output_format, quality)
                        st.image(converted_image, caption=f"Converted to {output_format}")

                elif file_type.startswith('video'):
                    output_format = st.selectbox("Output Format", ["MP4", "WebM", "GIF"])
                    compression = st.selectbox("Compression", ["High Quality", "Medium Quality", "Web Optimized"])

                    if st.button("Convert Video"):
                        conversion_info = convert_video_format(uploaded_file, output_format, compression)
                        st.json(conversion_info)
                        st.info("Video conversion initiated. Download link will be provided upon completion.")

    with col2:
        # Word Cloud Generator
        with st.expander("☁️ Word Cloud Generator", expanded=True):
            st.subheader("Create Visual Word Clouds")

            text_input = st.text_area("Enter text for word cloud",
                                      "social media marketing digital content strategy engagement followers brand awareness")

            # Word cloud customization
            wordcloud_shape = st.selectbox("Shape", ["Rectangle", "Circle", "Heart", "Star"])
            color_scheme = st.selectbox("Color Scheme", ["Viridis", "Plasma", "Inferno", "Cool", "Warm"])
            max_words = st.slider("Maximum Words", 50, 200, 100)

            if st.button("Generate Word Cloud"):
                wordcloud_image = create_word_cloud(text_input, wordcloud_shape, color_scheme, max_words)
                st.image(wordcloud_image, caption="Generated Word Cloud")

                # Download word cloud
                img_buffer = io.BytesIO()
                wordcloud_image.save(img_buffer, format='PNG')
                st.download_button(
                    label="Download Word Cloud",
                    data=img_buffer.getvalue(),
                    file_name="wordcloud.png",
                    mime="image/png"
                )

        # Font Tester
        with st.expander("🔤 Font & Typography Tester"):
            st.subheader("Test Fonts for Social Media")

            sample_text = st.text_input("Sample Text", "Your Brand Message Here")
            font_category = st.selectbox("Font Category", ["Sans-serif", "Serif", "Script", "Display", "Monospace"])

            # Font styling options
            col_a, col_b = st.columns(2)
            with col_a:
                font_weight = st.selectbox("Font Weight", ["Normal", "Bold", "Light"])
                font_style = st.selectbox("Font Style", ["Normal", "Italic"])

            with col_b:
                text_color = st.color_picker("Text Color", "#000000")
                background_color = st.color_picker("Background Color", "#FFFFFF")

            if st.button("Preview Typography"):
                typography_preview = create_typography_preview(sample_text, font_category, font_weight, font_style,
                                                               text_color, background_color)
                st.image(typography_preview, caption="Typography Preview")

        # Social Media Size Calculator
        with st.expander("📐 Social Media Size Calculator"):
            st.subheader("Calculate Optimal Image/Video Sizes")

            platform = st.selectbox("Platform", ["Instagram", "Facebook", "Twitter", "LinkedIn", "TikTok", "YouTube"])
            content_type = st.selectbox("Content Type",
                                        ["Feed Post", "Story", "Cover Photo", "Profile Picture", "Video"])

            if st.button("Get Optimal Sizes"):
                optimal_sizes = get_optimal_media_sizes(platform, content_type)

                st.write("**Optimal Dimensions:**")
                for size_type, dimensions in optimal_sizes.items():
                    st.write(f"**{size_type}:** {dimensions['width']} x {dimensions['height']} pixels")
                    st.write(f"   Aspect Ratio: {dimensions['aspect_ratio']}")
                    st.write(f"   Best Use: {dimensions['use_case']}")
                    st.write("---")

        # Backup & Export Manager
        with st.expander("💾 Data Backup & Export Manager"):
            st.subheader("Backup Your Social Media Data")

            backup_platforms = st.multiselect("Platforms to Backup", [
                "Instagram", "Facebook", "Twitter", "LinkedIn", "TikTok", "YouTube"
            ])

            backup_data_types = st.multiselect("Data Types", [
                "Posts", "Comments", "Messages", "Followers", "Analytics", "Media Files"
            ])

            export_format = st.selectbox("Export Format", ["JSON", "CSV", "PDF Report", "ZIP Archive"])

            if st.button("Create Backup"):
                backup_info = create_social_media_backup(backup_platforms, backup_data_types, export_format)

                st.success("Backup request submitted!")
                st.json(backup_info)
                st.info("Backup files will be prepared and download links will be provided via email.")

        # Privacy Checker
        with st.expander("🔒 Privacy & Security Checker"):
            st.subheader("Check Account Privacy Settings")

            platform_to_check = st.selectbox("Platform to Check", ["Instagram", "Facebook", "Twitter", "LinkedIn"],
                                             key="privacy_platform")

            privacy_concerns = st.multiselect("Privacy Concerns", [
                "Public Profile", "Location Sharing", "Contact Sync", "Data Collection", "Third-party Apps"
            ])

            if st.button("Check Privacy Settings"):
                privacy_report = check_privacy_settings(platform_to_check, privacy_concerns)

                st.write("**Privacy Report:**")
                for concern, status in privacy_report.items():
                    status_emoji = "✅" if status['secure'] else "⚠️"
                    st.write(f"{status_emoji} **{concern}:** {status['description']}")
                    if not status['secure']:
                        st.write(f"   💡 Recommendation: {status['recommendation']}")
                    st.write("---")

# Category 12: AI-Powered Social Media Tools
elif selected_category == "🤖 AI-Powered Tools":
    st.header("🤖 AI-Powered Social Media Tools")

    col1, col2 = st.columns(2)

    with col1:
        # AI Content Generator
        with st.expander("✍️ AI Content Generator", expanded=True):
            st.subheader("Generate AI-Powered Content")

            content_type = st.selectbox("Content Type", [
                "Social Media Post", "Blog Article", "Product Description", "Email Newsletter", "Video Script"
            ])

            content_topic = st.text_input("Topic/Theme", "Digital marketing trends")
            content_tone = st.selectbox("Tone", ["Professional", "Casual", "Humorous", "Inspirational", "Educational"])
            content_length = st.selectbox("Length",
                                          ["Short (50-100 words)", "Medium (100-300 words)", "Long (300+ words)"])

            target_audience = st.text_input("Target Audience", "Small business owners")
            key_points = st.text_area("Key Points to Include (optional)", "SEO, social media, content marketing")

            if st.button("Generate AI Content"):
                ai_content = generate_ai_content(content_type, content_topic, content_tone, content_length,
                                                 target_audience, key_points)

                st.write("**Generated Content:**")
                st.text_area("AI Content", ai_content, height=200)

                # Content analysis
                content_analysis = analyze_content_quality(ai_content)

                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.metric("Readability", f"{content_analysis['readability']}/10")
                with col_b:
                    st.metric("Engagement Score", f"{content_analysis['engagement_score']}/10")
                with col_c:
                    st.metric("SEO Score", f"{content_analysis['seo_score']}/10")

        # AI Image Generator
        with st.expander("🎨 AI Image Generator"):
            st.subheader("Create AI-Generated Images")

            image_prompt = st.text_area("Image Description", "A modern workspace with laptop, coffee, and plants")
            image_style = st.selectbox("Style", [
                "Photorealistic", "Digital Art", "Illustration", "Cartoon", "Abstract", "Minimalist"
            ])

            image_dimensions = st.selectbox("Dimensions",
                                            ["Square (1:1)", "Portrait (4:5)", "Landscape (16:9)", "Story (9:16)"])
            color_preference = st.selectbox("Color Preference",
                                            ["Vibrant", "Muted", "Monochrome", "Warm Tones", "Cool Tones"])

            if st.button("Generate AI Image"):
                # Simulate AI image generation
                ai_image_info = generate_ai_image_placeholder(image_prompt, image_style, image_dimensions,
                                                              color_preference)

                st.success("AI image generation request submitted!")
                st.json(ai_image_info)
                st.info(
                    "Note: This is a simulation. In production, integrate with AI image generation APIs like DALL-E, Midjourney, or Stable Diffusion.")

        # AI Chatbot Builder
        with st.expander("🤖 AI Chatbot Builder"):
            st.subheader("Build Customer Service Chatbots")

            chatbot_name = st.text_input("Chatbot Name", "CustomerHelper")
            chatbot_personality = st.selectbox("Personality",
                                               ["Friendly", "Professional", "Helpful", "Casual", "Formal"])

            # Knowledge base
            st.write("**Knowledge Base:**")
            faq_data = st.text_area("FAQ Data (question:answer format)",
                                    "What are your business hours?:We're open 9 AM to 6 PM Monday to Friday\n" +
                                    "How can I contact support?:You can reach us at support@company.com\n" +
                                    "What's your return policy?:We offer 30-day returns on all products")

            response_style = st.selectbox("Response Style", ["Concise", "Detailed", "Conversational", "Step-by-step"])

            if st.button("Build Chatbot"):
                chatbot_config = build_ai_chatbot(chatbot_name, chatbot_personality, faq_data, response_style)

                st.success("Chatbot created successfully!")
                st.json(chatbot_config)

                # Test the chatbot
                st.write("**Test Your Chatbot:**")
                test_question = st.text_input("Ask a question:")
                if test_question:
                    chatbot_response = simulate_chatbot_response(test_question, chatbot_config)
                    st.write(f"**{chatbot_name}:** {chatbot_response}")

    with col2:
        # AI Sentiment Analysis
        with st.expander("😊 AI Sentiment Analysis", expanded=True):
            st.subheader("Analyze Content Sentiment")

            text_to_analyze = st.text_area("Text to Analyze",
                                           "I love this new product! It's amazing and exactly what I needed.")
            analysis_type = st.selectbox("Analysis Type", ["Basic Sentiment", "Emotion Detection", "Intent Analysis"])

            if st.button("Analyze Sentiment"):
                sentiment_results = analyze_text_sentiment(text_to_analyze, analysis_type)

                # Display results
                if analysis_type == "Basic Sentiment":
                    sentiment = sentiment_results['sentiment']
                    confidence = sentiment_results['confidence']

                    sentiment_emoji = "😊" if sentiment == "positive" else "😞" if sentiment == "negative" else "😐"
                    st.write(f"**Sentiment:** {sentiment_emoji} {sentiment.title()}")
                    st.write(f"**Confidence:** {confidence:.1%}")

                    # Sentiment meter
                    st.progress(confidence)

                elif analysis_type == "Emotion Detection":
                    emotions = sentiment_results['emotions']

                    st.write("**Detected Emotions:**")
                    for emotion, score in emotions.items():
                        st.write(f"• {emotion.title()}: {score:.1%}")

                # Recommendations
                st.write("**Recommendations:**")
                for rec in sentiment_results['recommendations']:
                    st.write(f"• {rec}")

        # AI Hashtag Generator
        with st.expander("🏷️ AI Hashtag Generator"):
            st.subheader("Generate Smart Hashtags")

            post_content = st.text_area("Post Content",
                                        "Just finished an amazing workout at the gym! Feeling strong and energized.")
            target_platform = st.selectbox("Target Platform", ["Instagram", "Twitter", "LinkedIn", "TikTok"],
                                           key="ai_hashtag_platform")
            hashtag_strategy = st.selectbox("Strategy",
                                            ["High Reach", "Niche Targeting", "Trending", "Branded", "Mixed"])

            max_hashtags = st.slider("Maximum Hashtags", 5, 30, 15)

            if st.button("Generate AI Hashtags"):
                ai_hashtags = generate_ai_hashtags(post_content, target_platform, hashtag_strategy, max_hashtags)

                st.write("**Generated Hashtags:**")
                hashtag_text = " ".join(ai_hashtags['hashtags'])
                st.text_area("Copy these hashtags:", hashtag_text, height=100)

                # Hashtag analysis
                st.write("**Hashtag Strategy Breakdown:**")
                for category, tags in ai_hashtags['breakdown'].items():
                    st.write(f"**{category}:** {', '.join(tags)}")

        # AI Performance Predictor
        with st.expander("📈 AI Performance Predictor"):
            st.subheader("Predict Post Performance")

            post_preview = st.text_area("Post Content Preview",
                                        "Excited to share our new product launch! Check out the innovative features.")
            post_time = st.time_input("Planned Post Time", datetime.time(10, 0))
            post_day = st.selectbox("Day of Week",
                                    ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])

            has_media = st.checkbox("Includes media (image/video)")
            media_type = st.selectbox("Media Type", ["Image", "Video", "Carousel", "Story"]) if has_media else None

            if st.button("Predict Performance"):
                performance_prediction = predict_post_performance(post_preview, post_time, post_day, has_media,
                                                                  media_type)

                # Performance metrics
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.metric("Predicted Likes", f"{performance_prediction['likes']:,}")
                with col_b:
                    st.metric("Predicted Comments", f"{performance_prediction['comments']:,}")
                with col_c:
                    st.metric("Engagement Rate", f"{performance_prediction['engagement_rate']:.1f}%")

                # Performance factors
                st.write("**Performance Factors:**")
                factors = performance_prediction['factors']

                positive_factors = [f"✅ {factor}" for factor in factors['positive']]
                negative_factors = [f"❌ {factor}" for factor in factors['negative']]

                for factor in positive_factors + negative_factors:
                    st.write(factor)

                # Optimization suggestions
                st.write("**Optimization Suggestions:**")
                for suggestion in performance_prediction['suggestions']:
                    st.write(f"💡 {suggestion}")

        # AI Content Optimizer
        with st.expander("⚡ AI Content Optimizer"):
            st.subheader("Optimize Content for Better Performance")

            original_content = st.text_area("Original Content", "Check out our new product. It's really good.")
            optimization_goal = st.selectbox("Optimization Goal", [
                "Increase Engagement", "Improve Readability", "Boost SEO", "Enhance CTR", "Better Accessibility"
            ])

            platform_optimize = st.selectbox("Target Platform", ["Instagram", "Facebook", "Twitter", "LinkedIn"],
                                             key="optimize_platform")

            if st.button("Optimize Content"):
                optimized_content = optimize_content_with_ai(original_content, optimization_goal, platform_optimize)

                col_a, col_b = st.columns(2)

                with col_a:
                    st.write("**Original Content:**")
                    st.text_area("Original", original_content, height=150, disabled=True)

                with col_b:
                    st.write("**Optimized Content:**")
                    st.text_area("Optimized", optimized_content['optimized_text'], height=150)

                # Improvement metrics
                improvements = optimized_content['improvements']

                st.write("**Improvements Made:**")
                for improvement in improvements:
                    st.write(f"✨ {improvement}")

                # Performance comparison
                st.write("**Performance Comparison:**")
                comparison_data = optimized_content['comparison']

                metrics_df = pd.DataFrame({
                    'Metric': list(comparison_data.keys()),
                    'Original': [comparison_data[k]['original'] for k in comparison_data.keys()],
                    'Optimized': [comparison_data[k]['optimized'] for k in comparison_data.keys()],
                    'Improvement': [comparison_data[k]['improvement'] for k in comparison_data.keys()]
                })

                st.dataframe(metrics_df)

# Footer
st.markdown("---")
st.markdown("### 🚀 Social Media Tools Platform")
st.markdown("**Powered by Streamlit** • All tools are designed for professional social media management")
st.markdown("Made with ❤️ for content creators, marketers, and social media professionals")
