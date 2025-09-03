import json
import datetime
import random
import re


def generate_video_intro_specs(brand_name, tagline, duration, style):
    """Generate video intro specifications"""

    style_configs = {
        "Modern": {
            "colors": ["#4A90E2", "#FFFFFF", "#2C3E50"],
            "fonts": ["Helvetica Neue", "Arial", "Sans-serif"],
            "effects": ["fade_in", "slide_up", "glow"],
            "music_style": "electronic"
        },
        "Classic": {
            "colors": ["#2C3E50", "#ECF0F1", "#34495E"],
            "fonts": ["Times New Roman", "Georgia", "Serif"],
            "effects": ["fade_in", "zoom", "classic_wipe"],
            "music_style": "orchestral"
        },
        "Gaming": {
            "colors": ["#8E44AD", "#F39C12", "#E74C3C"],
            "fonts": ["Impact", "Arial Black", "Bold Sans"],
            "effects": ["glitch", "neon_glow", "particle_burst"],
            "music_style": "electronic_intense"
        },
        "Tech": {
            "colors": ["#3498DB", "#2C3E50", "#1ABC9C"],
            "fonts": ["Roboto", "Open Sans", "Modern Sans"],
            "effects": ["digital_transition", "grid_reveal", "tech_scan"],
            "music_style": "ambient_tech"
        }
    }

    config = style_configs.get(style, style_configs["Modern"])

    # Create timeline
    timeline = []
    segment_duration = duration / 3

    # Intro animation
    timeline.append({
        "start_time": 0,
        "duration": segment_duration,
        "action": "brand_logo_animation",
        "effects": config["effects"][:2],
        "colors": config["colors"][:2]
    })

    # Brand name reveal
    timeline.append({
        "start_time": segment_duration,
        "duration": segment_duration,
        "action": "brand_name_reveal",
        "text": brand_name,
        "font": config["fonts"][0],
        "effects": config["effects"][1:],
        "colors": config["colors"]
    })

    # Tagline and outro
    timeline.append({
        "start_time": segment_duration * 2,
        "duration": segment_duration,
        "action": "tagline_display",
        "text": tagline,
        "font": config["fonts"][1],
        "effects": ["fade_in", "hold", "fade_out"],
        "colors": config["colors"][1:]
    })

    specs = {
        "brand_name": brand_name,
        "tagline": tagline,
        "duration_seconds": duration,
        "style": style,
        "resolution": "1920x1080",
        "frame_rate": "30fps",
        "audio": {
            "music_style": config["music_style"],
            "volume": "background_level",
            "fade_in": True,
            "fade_out": True
        },
        "visual_elements": config,
        "timeline": timeline,
        "export_settings": {
            "format": "MP4",
            "codec": "H.264",
            "quality": "high",
            "bitrate": "5000kbps"
        }
    }

    return specs


def generate_subtitles(transcript, style):
    """Generate SRT subtitle file from transcript"""

    # Split transcript into sentences
    sentences = re.split(r'[.!?]+', transcript)
    sentences = [s.strip() for s in sentences if s.strip()]

    # Style configurations
    style_configs = {
        "Standard": {"font_size": 16, "color": "white", "background": "black", "position": "bottom"},
        "Bold": {"font_size": 18, "color": "white", "background": "black", "bold": True, "position": "bottom"},
        "Highlighted": {"font_size": 16, "color": "black", "background": "yellow", "position": "bottom"},
        "Minimal": {"font_size": 14, "color": "white", "background": "transparent", "position": "bottom"}
    }

    config = style_configs.get(style, style_configs["Standard"])

    # Generate SRT format
    srt_content = ""
    words_per_subtitle = 8  # Average words per subtitle
    seconds_per_subtitle = 3  # Duration of each subtitle

    current_time = 0
    subtitle_index = 1

    for sentence in sentences:
        words = sentence.split()

        # Split long sentences into chunks
        for i in range(0, len(words), words_per_subtitle):
            chunk_words = words[i:i + words_per_subtitle]
            subtitle_text = " ".join(chunk_words)

            # Calculate timing
            start_time = format_srt_time(current_time)
            end_time = format_srt_time(current_time + seconds_per_subtitle)

            # Add subtitle entry
            srt_content += f"{subtitle_index}\n"
            srt_content += f"{start_time} --> {end_time}\n"
            srt_content += f"{subtitle_text}\n\n"

            current_time += seconds_per_subtitle
            subtitle_index += 1

    return srt_content


def format_srt_time(seconds):
    """Format time in SRT format (HH:MM:SS,mmm)"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    milliseconds = int((seconds % 1) * 1000)

    return f"{hours:02d}:{minutes:02d}:{secs:02d},{milliseconds:03d}"


def generate_video_effects(effect_type, intensity):
    """Generate video effect presets"""

    effect_presets = {
        "Transitions": {
            "fade": {"duration": 1.0, "easing": "ease_in_out"},
            "slide": {"direction": "left_to_right", "duration": 0.8, "easing": "ease_out"},
            "zoom": {"scale_start": 1.0, "scale_end": 1.2, "duration": 1.2},
            "wipe": {"direction": "horizontal", "duration": 1.0},
            "dissolve": {"opacity_curve": "smooth", "duration": 1.5}
        },
        "Filters": {
            "color_correction": {
                "brightness": intensity * 0.1,
                "contrast": 1.0 + (intensity * 0.1),
                "saturation": 1.0 + (intensity * 0.15),
                "temperature": intensity * 200
            },
            "vintage": {
                "sepia": intensity * 0.3,
                "vignette": intensity * 0.2,
                "grain": intensity * 0.1,
                "fade": intensity * 0.15
            },
            "cinematic": {
                "letterbox": True,
                "color_grade": "teal_orange",
                "contrast": 1.0 + (intensity * 0.2),
                "shadows": -(intensity * 10),
                "highlights": -(intensity * 15)
            }
        },
        "Overlays": {
            "particles": {
                "count": intensity * 50,
                "size_range": [2, 8],
                "color": "white",
                "opacity": 0.7,
                "movement": "floating"
            },
            "light_leaks": {
                "intensity": intensity * 0.5,
                "color": "#FFA500",
                "position": "random",
                "blur": intensity * 2
            },
            "bokeh": {
                "size": intensity * 5,
                "opacity": 0.6,
                "count": intensity * 20,
                "colors": ["#FFFFFF", "#FFD700", "#FF69B4"]
            }
        },
        "Color Grading": {
            "warm": {
                "temperature": intensity * 300,
                "tint": intensity * 50,
                "highlights": {"red": 1.1, "green": 1.0, "blue": 0.9},
                "shadows": {"red": 0.9, "green": 0.95, "blue": 1.1}
            },
            "cool": {
                "temperature": -(intensity * 300),
                "tint": -(intensity * 50),
                "highlights": {"red": 0.9, "green": 1.0, "blue": 1.1},
                "shadows": {"red": 1.1, "green": 0.95, "blue": 0.9}
            },
            "dramatic": {
                "contrast": 1.0 + (intensity * 0.3),
                "saturation": 1.0 + (intensity * 0.2),
                "shadows": -(intensity * 20),
                "highlights": intensity * 15,
                "clarity": intensity * 30
            }
        }
    }

    base_preset = effect_presets.get(effect_type, effect_presets["Filters"])

    return {
        "effect_type": effect_type,
        "intensity": intensity,
        "presets": base_preset,
        "usage_instructions": f"Apply {effect_type.lower()} with intensity level {intensity}/10",
        "compatible_software": ["Adobe Premiere Pro", "Final Cut Pro", "DaVinci Resolve", "After Effects"],
        "rendering_notes": f"Recommended render quality: {'High' if intensity > 7 else 'Medium' if intensity > 4 else 'Standard'}"
    }


def calculate_video_compression(original_size_mb, target_quality, output_format):
    """Calculate video compression settings and estimated output size"""

    # Quality multipliers for size estimation
    quality_multipliers = {
        "High": 0.8,
        "Medium": 0.5,
        "Low": 0.3,
        "Web Optimized": 0.4
    }

    # Format efficiency (compression ratio compared to original)
    format_efficiency = {
        "MP4": 1.0,
        "WebM": 0.85,
        "AVI": 1.2,
        "MOV": 1.1
    }

    quality_multiplier = quality_multipliers.get(target_quality, 0.5)
    format_multiplier = format_efficiency.get(output_format, 1.0)

    estimated_size = original_size_mb * quality_multiplier * format_multiplier
    compression_ratio = (original_size_mb - estimated_size) / original_size_mb * 100

    # Recommended settings based on quality and format
    settings_map = {
        ("High", "MP4"): {"bitrate": "5000kbps", "codec": "H.264", "preset": "slow"},
        ("Medium", "MP4"): {"bitrate": "3000kbps", "codec": "H.264", "preset": "medium"},
        ("Low", "MP4"): {"bitrate": "1500kbps", "codec": "H.264", "preset": "fast"},
        ("Web Optimized", "MP4"): {"bitrate": "2000kbps", "codec": "H.264", "preset": "medium"},
        ("High", "WebM"): {"bitrate": "4000kbps", "codec": "VP9", "preset": "slow"},
        ("Medium", "WebM"): {"bitrate": "2500kbps", "codec": "VP9", "preset": "medium"},
        ("High", "AVI"): {"bitrate": "6000kbps", "codec": "Xvid", "preset": "high"},
        ("Medium", "AVI"): {"bitrate": "4000kbps", "codec": "Xvid", "preset": "medium"}
    }

    settings = settings_map.get((target_quality, output_format),
                                {"bitrate": "3000kbps", "codec": "H.264", "preset": "medium"})

    return {
        "original_size_mb": original_size_mb,
        "estimated_output_size_mb": round(estimated_size, 2),
        "compression_ratio_percent": round(compression_ratio, 1),
        "space_saved_mb": round(original_size_mb - estimated_size, 2),
        "target_quality": target_quality,
        "output_format": output_format,
        "recommended_settings": settings,
        "estimated_processing_time_minutes": round(original_size_mb / 50, 1),  # Rough estimate
        "quality_notes": get_quality_notes(target_quality),
        "optimization_tips": get_optimization_tips(target_quality, output_format)
    }


def get_quality_notes(quality):
    """Get quality-specific notes"""
    notes = {
        "High": "Best quality with minimal compression artifacts. Suitable for professional use.",
        "Medium": "Good balance between quality and file size. Recommended for most social media platforms.",
        "Low": "Significant compression with visible quality loss. Use only when file size is critical.",
        "Web Optimized": "Optimized for web streaming with good quality-to-size ratio."
    }
    return notes.get(quality, "Standard quality compression.")


def get_optimization_tips(quality, format):
    """Get optimization tips based on settings"""
    tips = [
        f"For {format} format: Use variable bitrate (VBR) for better quality distribution",
        f"Consider two-pass encoding for {quality.lower()} quality targets",
        "Remove unnecessary metadata to reduce file size",
        "Use frame rate optimization (24fps for film, 30fps for web, 60fps for gaming)"
    ]

    if quality == "Web Optimized":
        tips.append("Enable fast start (move moov atom to beginning) for web streaming")

    if format == "WebM":
        tips.append("WebM is ideal for web use and offers better compression than MP4")

    return tips


def analyze_video_performance(views, likes, comments, shares):
    """Analyze video performance metrics"""

    # Calculate engagement rates
    total_engagements = likes + comments + shares
    engagement_rate = (total_engagements / max(views, 1)) * 100

    like_rate = (likes / max(views, 1)) * 100
    comment_rate = (comments / max(views, 1)) * 100
    share_rate = (shares / max(views, 1)) * 100

    # Calculate ratios
    comment_to_like_ratio = comments / max(likes, 1)
    share_to_like_ratio = shares / max(likes, 1)

    # Performance assessment
    performance_score = 0
    performance_notes = []

    # Engagement rate benchmarks
    if engagement_rate > 6:
        performance_score += 25
        performance_notes.append("Excellent engagement rate")
    elif engagement_rate > 3:
        performance_score += 20
        performance_notes.append("Good engagement rate")
    elif engagement_rate > 1:
        performance_score += 15
        performance_notes.append("Average engagement rate")
    else:
        performance_score += 5
        performance_notes.append("Low engagement rate - consider improving content")

    # Comment engagement
    if comment_to_like_ratio > 0.1:
        performance_score += 20
        performance_notes.append("High comment engagement - audience is actively discussing")
    elif comment_to_like_ratio > 0.05:
        performance_score += 15
        performance_notes.append("Good comment engagement")
    else:
        performance_score += 5
        performance_notes.append("Consider adding call-to-action to encourage comments")

    # Share/virality potential
    if share_to_like_ratio > 0.1:
        performance_score += 25
        performance_notes.append("High viral potential - content is being shared actively")
    elif share_to_like_ratio > 0.03:
        performance_score += 15
        performance_notes.append("Good shareability")
    else:
        performance_score += 5
        performance_notes.append("Low share rate - consider more shareable content")

    # View count assessment (relative performance)
    if views > 10000:
        performance_score += 20
        performance_notes.append("High view count reached")
    elif views > 1000:
        performance_score += 15
        performance_notes.append("Good view count")
    elif views > 100:
        performance_score += 10
        performance_notes.append("Moderate view count")
    else:
        performance_score += 5
        performance_notes.append("Low view count - focus on discoverability")

    # Content optimization suggestions
    suggestions = []

    if engagement_rate < 2:
        suggestions.append("Add compelling hooks in the first 3 seconds")
        suggestions.append("Include clear call-to-actions")
        suggestions.append("Use trending hashtags and keywords")

    if comment_rate < 0.5:
        suggestions.append("Ask questions in your content")
        suggestions.append("Create controversial or discussion-worthy topics")
        suggestions.append("Respond to comments to encourage more engagement")

    if share_rate < 0.3:
        suggestions.append("Create more relatable or educational content")
        suggestions.append("Add value that viewers want to share with others")
        suggestions.append("Use emotion-triggering content (humor, inspiration, surprise)")

    return {
        "engagement_rate": engagement_rate,
        "like_rate": like_rate,
        "comment_rate": comment_rate,
        "share_rate": share_rate,
        "comment_to_like_ratio": comment_to_like_ratio,
        "share_to_like_ratio": share_to_like_ratio,
        "performance_score": min(100, performance_score),
        "performance_notes": performance_notes,
        "optimization_suggestions": suggestions,
        "benchmark_comparison": {
            "engagement_rate": "Above average" if engagement_rate > 3 else "Average" if engagement_rate > 1 else "Below average",
            "virality_potential": "High" if share_to_like_ratio > 0.1 else "Medium" if share_to_like_ratio > 0.03 else "Low"
        }
    }


def generate_video_script(topic, duration_minutes, video_type, target_audience):
    """Generate video script template"""

    # Script structure based on video type
    structures = {
        "Educational": ["hook", "introduction", "main_content", "recap", "call_to_action"],
        "Entertainment": ["attention_grabber", "setup", "content_delivery", "climax", "conclusion"],
        "Product_Demo": ["problem_introduction", "solution_reveal", "demonstration", "benefits", "offer"],
        "Story_Telling": ["setting", "character_introduction", "conflict", "resolution", "moral"],
        "How_To": ["what_you_will_learn", "materials_needed", "step_by_step", "common_mistakes", "next_steps"]
    }

    structure = structures.get(video_type, structures["Educational"])

    # Time allocation per section
    total_seconds = duration_minutes * 60
    time_per_section = total_seconds / len(structure)

    script_sections = []
    current_time = 0

    for section in structure:
        section_duration = time_per_section

        # Adjust timing for different sections
        if section in ["hook", "attention_grabber"]:
            section_duration = min(15, total_seconds * 0.1)  # Max 15 seconds or 10% of video
        elif section in ["call_to_action", "offer", "next_steps"]:
            section_duration = min(30, total_seconds * 0.15)  # Max 30 seconds or 15% of video

        script_sections.append({
            "section": section,
            "start_time": f"{int(current_time // 60):02d}:{int(current_time % 60):02d}",
            "duration_seconds": int(section_duration),
            "content_template": get_section_template(section, topic, target_audience),
            "visual_notes": get_visual_suggestions(section, video_type),
            "audio_notes": get_audio_suggestions(section)
        })

        current_time += section_duration

    return {
        "topic": topic,
        "duration_minutes": duration_minutes,
        "video_type": video_type,
        "target_audience": target_audience,
        "script_structure": script_sections,
        "total_estimated_words": estimate_word_count(duration_minutes),
        "delivery_notes": get_delivery_notes(video_type, target_audience),
        "equipment_suggestions": get_equipment_suggestions(video_type)
    }


def get_section_template(section, topic, audience):
    """Get content template for script section"""
    templates = {
        "hook": f"Did you know that [surprising fact about {topic}]? In the next {topic} minutes, I'll show you exactly how to...",
        "introduction": f"Hi everyone! I'm [Your Name] and today we're diving deep into {topic}. If you're {audience}, this video is perfect for you.",
        "main_content": f"Let's break down {topic} into [3-5] key points that will help you...",
        "attention_grabber": f"Wait until you see what happens when [create curiosity about {topic}]...",
        "problem_introduction": f"Have you ever struggled with {topic}? You're not alone. [Statistics or common issues]",
        "demonstration": f"Now let me show you exactly how this works with {topic}...",
        "call_to_action": f"If you found this {topic} guide helpful, please like this video and subscribe for more content like this!",
        "recap": f"To summarize what we covered about {topic}: [bullet points of main takeaways]"
    }
    return templates.get(section, f"[Content for {section} goes here]")


def get_visual_suggestions(section, video_type):
    """Get visual suggestions for each section"""
    visual_map = {
        "hook": ["Close-up shot", "Dynamic graphics", "Quick cuts"],
        "introduction": ["Medium shot", "Lower third graphics", "Consistent lighting"],
        "main_content": ["Screen recordings", "B-roll footage", "Diagrams/charts"],
        "demonstration": ["Close-up hands", "Multiple angles", "Clear visibility"],
        "call_to_action": ["Subscribe animation", "End screen elements", "Channel branding"]
    }
    return visual_map.get(section, ["Standard shot", "Good lighting", "Clear visuals"])


def get_audio_suggestions(section):
    """Get audio suggestions for each section"""
    audio_map = {
        "hook": ["Energetic music", "Sound effects", "Clear narration"],
        "introduction": ["Background music (low)", "Consistent audio levels"],
        "main_content": ["Minimal background music", "Clear speech", "Audio cues"],
        "call_to_action": ["Upbeat music", "Sound notification"],
        "conclusion": ["Outro music", "Fade out effect"]
    }
    return audio_map.get(section, ["Clear audio", "Consistent levels"])


def estimate_word_count(duration_minutes):
    """Estimate word count based on video duration"""
    # Average speaking rate: 150-160 words per minute
    words_per_minute = 155
    return duration_minutes * words_per_minute


def get_delivery_notes(video_type, audience):
    """Get delivery style notes"""
    notes = {
        "Educational": "Speak clearly and at moderate pace. Use pauses for emphasis. Be authoritative but approachable.",
        "Entertainment": "High energy, varied intonation. Use humor and personality. Keep pace engaging.",
        "Product_Demo": "Clear, step-by-step delivery. Use descriptive language. Address potential questions.",
        "Story_Telling": "Varied pace for dramatic effect. Use emotion and personal connection.",
        "How_To": "Patient, instructional tone. Repeat key steps. Check for understanding."
    }
    return notes.get(video_type, "Natural, conversational delivery appropriate for your audience.")


def get_equipment_suggestions(video_type):
    """Get equipment suggestions based on video type"""
    equipment = {
        "Educational": ["Good microphone", "Stable tripod", "Ring light or softbox", "Clean background"],
        "Entertainment": ["Multiple camera angles", "Good audio", "Creative lighting", "Props as needed"],
        "Product_Demo": ["Macro lens capability", "Good lighting for close-ups", "Stable hands or tripod"],
        "Story_Telling": ["Good audio quality", "Varied shots/locations", "Mood lighting"],
        "How_To": ["Clear camera positioning", "Good lighting for detailed work", "Backup recording"]
    }
    return equipment.get(video_type, ["Camera/smartphone", "Good lighting", "Clear audio", "Stable recording setup"])
