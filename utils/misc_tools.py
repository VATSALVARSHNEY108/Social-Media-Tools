import hashlib
import random
import string
import datetime
import json
import base64
import io
import qrcode
from PIL import Image, ImageDraw, ImageFont, ImageColor
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import re
from wordcloud import WordCloud
import numpy as np


def generate_secure_password(length, include_uppercase, include_lowercase, include_numbers, include_symbols):
    """Generate a secure password with specified criteria"""

    character_sets = []
    if include_uppercase:
        character_sets.append(string.ascii_uppercase)
    if include_lowercase:
        character_sets.append(string.ascii_lowercase)
    if include_numbers:
        character_sets.append(string.digits)
    if include_symbols:
        character_sets.append("!@#$%^&*()_+-=[]{}|;:,.<>?")

    if not character_sets:
        return "Error: At least one character type must be selected"

    # Ensure at least one character from each selected set
    password = []
    for char_set in character_sets:
        password.append(random.choice(char_set))

    # Fill remaining length with random characters from all selected sets
    all_chars = ''.join(character_sets)
    for _ in range(length - len(password)):
        password.append(random.choice(all_chars))

    # Shuffle the password
    random.shuffle(password)

    return ''.join(password)


def check_password_strength(password):
    """Check password strength and provide recommendations"""

    score = 0
    tips = []

    # Length check
    if len(password) >= 12:
        score += 25
    elif len(password) >= 8:
        score += 15
        tips.append("Consider using 12+ characters for better security")
    else:
        score += 5
        tips.append("Use at least 8 characters (12+ recommended)")

    # Character variety checks
    if re.search(r'[A-Z]', password):
        score += 20
    else:
        tips.append("Include uppercase letters")

    if re.search(r'[a-z]', password):
        score += 20
    else:
        tips.append("Include lowercase letters")

    if re.search(r'\d', password):
        score += 20
    else:
        tips.append("Include numbers")

    if re.search(r'[!@#$%^&*()_+\-=\[\]{}|;:,.<>?]', password):
        score += 15
    else:
        tips.append("Include special characters")

    # Common patterns check
    common_patterns = ['123', 'abc', 'qwe', 'password', '111', '000']
    if any(pattern in password.lower() for pattern in common_patterns):
        score -= 10
        tips.append("Avoid common patterns and dictionary words")

    # Determine strength level
    if score >= 80:
        level = "Very Strong"
    elif score >= 60:
        level = "Strong"
    elif score >= 40:
        level = "Moderate"
    elif score >= 20:
        level = "Weak"
    else:
        level = "Very Weak"

    if not tips:
        tips.append("Excellent password strength!")

    return {
        "score": min(100, max(0, score)),
        "level": level,
        "tips": tips
    }


def generate_color_palette(base_color, palette_type, num_colors):
    """Generate color palettes based on color theory"""

    # Convert hex to RGB
    base_rgb = ImageColor.getrgb(base_color)
    base_h, base_s, base_v = rgb_to_hsv(*base_rgb)

    colors = [base_color]

    if palette_type == "Monochromatic":
        # Variations in lightness/saturation
        for i in range(1, num_colors):
            new_s = max(0.1, min(1.0, base_s + (i * 0.15) - 0.3))
            new_v = max(0.2, min(1.0, base_v + (i * 0.1) - 0.2))
            new_rgb = hsv_to_rgb(base_h, new_s, new_v)
            colors.append(rgb_to_hex(*new_rgb))

    elif palette_type == "Analogous":
        # Colors adjacent on color wheel
        for i in range(1, num_colors):
            new_h = (base_h + (i * 30)) % 360
            new_rgb = hsv_to_rgb(new_h, base_s, base_v)
            colors.append(rgb_to_hex(*new_rgb))

    elif palette_type == "Complementary":
        # Opposite colors on color wheel
        comp_h = (base_h + 180) % 360
        comp_rgb = hsv_to_rgb(comp_h, base_s, base_v)
        colors.append(rgb_to_hex(*comp_rgb))

        # Add variations
        for i in range(2, num_colors):
            if i % 2 == 0:
                new_h = base_h
                new_s = max(0.1, base_s - (i * 0.1))
            else:
                new_h = comp_h
                new_s = max(0.1, base_s - (i * 0.1))
            new_rgb = hsv_to_rgb(new_h, new_s, base_v)
            colors.append(rgb_to_hex(*new_rgb))

    elif palette_type == "Triadic":
        # Three colors equally spaced on color wheel
        for i in range(1, min(3, num_colors)):
            new_h = (base_h + (i * 120)) % 360
            new_rgb = hsv_to_rgb(new_h, base_s, base_v)
            colors.append(rgb_to_hex(*new_rgb))

        # Add variations for remaining colors
        for i in range(3, num_colors):
            base_index = i % 3
            if base_index == 0:
                new_h = base_h
            elif base_index == 1:
                new_h = (base_h + 120) % 360
            else:
                new_h = (base_h + 240) % 360
            new_s = max(0.2, base_s - 0.2)
            new_rgb = hsv_to_rgb(new_h, new_s, base_v)
            colors.append(rgb_to_hex(*new_rgb))

    elif palette_type == "Split-Complementary":
        # Base color plus two colors adjacent to its complement
        comp_h = (base_h + 180) % 360
        split1_h = (comp_h + 30) % 360
        split2_h = (comp_h - 30) % 360

        split1_rgb = hsv_to_rgb(split1_h, base_s, base_v)
        split2_rgb = hsv_to_rgb(split2_h, base_s, base_v)

        colors.extend([rgb_to_hex(*split1_rgb), rgb_to_hex(*split2_rgb)])

        # Add variations for remaining colors
        for i in range(3, num_colors):
            variation_h = [base_h, split1_h, split2_h][i % 3]
            new_s = max(0.2, base_s - (i * 0.1))
            new_rgb = hsv_to_rgb(variation_h, new_s, base_v)
            colors.append(rgb_to_hex(*new_rgb))

    return colors[:num_colors]


def rgb_to_hsv(r, g, b):
    """Convert RGB to HSV"""
    r, g, b = r / 255.0, g / 255.0, b / 255.0
    max_val = max(r, g, b)
    min_val = min(r, g, b)
    diff = max_val - min_val

    # Hue calculation
    if diff == 0:
        h = 0
    elif max_val == r:
        h = (60 * ((g - b) / diff) + 360) % 360
    elif max_val == g:
        h = (60 * ((b - r) / diff) + 120) % 360
    else:
        h = (60 * ((r - g) / diff) + 240) % 360

    # Saturation calculation
    s = 0 if max_val == 0 else diff / max_val

    # Value calculation
    v = max_val

    return h, s, v


def hsv_to_rgb(h, s, v):
    """Convert HSV to RGB"""
    c = v * s
    x = c * (1 - abs((h / 60) % 2 - 1))
    m = v - c

    if 0 <= h < 60:
        r, g, b = c, x, 0
    elif 60 <= h < 120:
        r, g, b = x, c, 0
    elif 120 <= h < 180:
        r, g, b = 0, c, x
    elif 180 <= h < 240:
        r, g, b = 0, x, c
    elif 240 <= h < 300:
        r, g, b = x, 0, c
    else:
        r, g, b = c, 0, x

    r = int((r + m) * 255)
    g = int((g + m) * 255)
    b = int((b + m) * 255)

    return r, g, b


def rgb_to_hex(r, g, b):
    """Convert RGB to hex"""
    return f"#{r:02x}{g:02x}{b:02x}"


def analyze_color_harmony(color_palette):
    """Analyze color harmony and relationships"""

    analysis = {
        "total_colors": len(color_palette),
        "color_relationships": [],
        "dominant_hues": [],
        "saturation_range": {"min": 1.0, "max": 0.0},
        "brightness_range": {"min": 1.0, "max": 0.0},
        "harmony_score": 0
    }

    hues = []
    saturations = []
    brightnesses = []

    for color in color_palette:
        rgb = ImageColor.getrgb(color)
        h, s, v = rgb_to_hsv(*rgb)

        hues.append(h)
        saturations.append(s)
        brightnesses.append(v)

    # Analyze hue distribution
    hue_groups = {"warm": 0, "cool": 0, "neutral": 0}
    for h in hues:
        if 0 <= h <= 60 or 300 <= h <= 360:  # Reds, oranges, magentas
            hue_groups["warm"] += 1
        elif 120 <= h <= 240:  # Greens, cyans, blues
            hue_groups["cool"] += 1
        else:  # Yellows, yellow-greens, purples
            hue_groups["neutral"] += 1

    analysis["dominant_hues"] = [k for k, v in hue_groups.items() if v > 0]

    # Saturation and brightness ranges
    if saturations:
        analysis["saturation_range"] = {"min": min(saturations), "max": max(saturations)}
    if brightnesses:
        analysis["brightness_range"] = {"min": min(brightnesses), "max": max(brightnesses)}

    # Calculate harmony score
    harmony_score = 50  # Base score

    # Consistent saturation adds harmony
    sat_variance = np.var(saturations) if saturations else 0
    if sat_variance < 0.1:
        harmony_score += 20
    elif sat_variance < 0.2:
        harmony_score += 10

    # Good brightness distribution
    bright_variance = np.var(brightnesses) if brightnesses else 0
    if 0.1 < bright_variance < 0.3:
        harmony_score += 15

    # Balanced warm/cool distribution
    total_colors = len(color_palette)
    if total_colors > 1:
        warm_ratio = hue_groups["warm"] / total_colors
        cool_ratio = hue_groups["cool"] / total_colors
        if 0.3 <= warm_ratio <= 0.7 and 0.3 <= cool_ratio <= 0.7:
            harmony_score += 15

    analysis["harmony_score"] = min(100, harmony_score)

    # Color relationships
    for i, color1 in enumerate(color_palette):
        for j, color2 in enumerate(color_palette[i + 1:], i + 1):
            rgb1 = ImageColor.getrgb(color1)
            rgb2 = ImageColor.getrgb(color2)
            h1, s1, v1 = rgb_to_hsv(*rgb1)
            h2, s2, v2 = rgb_to_hsv(*rgb2)

            hue_diff = abs(h1 - h2)
            if hue_diff > 180:
                hue_diff = 360 - hue_diff

            if hue_diff < 30:
                relationship = "Analogous"
            elif 150 < hue_diff < 210:
                relationship = "Complementary"
            elif 90 < hue_diff < 150:
                relationship = "Triadic"
            else:
                relationship = "Custom"

            analysis["color_relationships"].append({
                "color1": color1,
                "color2": color2,
                "relationship": relationship,
                "hue_difference": round(hue_diff, 1)
            })

    return analysis


def convert_time_zones(original_time, original_timezone, target_timezones):
    """Convert time across different time zones"""

    # Timezone offset mappings (simplified)
    timezone_offsets = {
        "EST (Eastern)": -5,
        "PST (Pacific)": -8,
        "GMT (Greenwich)": 0,
        "CET (Central European)": 1,
        "IST (India)": 5.5,
        "JST (Japan)": 9,
        "AEST (Australia Eastern)": 10
    }

    original_offset = timezone_offsets.get(original_timezone, 0)

    # Convert original time to UTC
    original_datetime = datetime.datetime.combine(datetime.date.today(), original_time)
    utc_datetime = original_datetime - datetime.timedelta(hours=original_offset)

    converted_times = {}

    for target_tz in target_timezones:
        target_offset = timezone_offsets.get(target_tz, 0)
        target_datetime = utc_datetime + datetime.timedelta(hours=target_offset)
        converted_times[target_tz] = target_datetime.strftime("%I:%M %p")

    return converted_times


def convert_image_format(uploaded_file, output_format, quality):
    """Convert image to different format"""

    try:
        image = Image.open(uploaded_file)

        # Convert based on output format
        if output_format == "PNG":
            output_image = image.convert("RGBA")
        elif output_format == "JPEG":
            # JPEG doesn't support transparency
            if image.mode in ("RGBA", "LA", "P"):
                background = Image.new("RGB", image.size, (255, 255, 255))
                if image.mode == "P":
                    image = image.convert("RGBA")
                background.paste(image, mask=image.split()[-1] if image.mode == "RGBA" else None)
                output_image = background
            else:
                output_image = image.convert("RGB")
        elif output_format == "WebP":
            output_image = image.convert("RGB")
        elif output_format == "GIF":
            output_image = image.convert("P", palette=Image.ADAPTIVE)
        else:
            output_image = image

        return output_image

    except Exception as e:
        return None


def convert_video_format(uploaded_file, output_format, compression):
    """Provide video conversion information"""

    # Video conversion parameters
    conversion_settings = {
        ("MP4", "High Quality"): {
            "codec": "H.264",
            "bitrate": "5000kbps",
            "resolution": "original",
            "estimated_size_reduction": "10-20%"
        },
        ("MP4", "Medium Quality"): {
            "codec": "H.264",
            "bitrate": "3000kbps",
            "resolution": "1080p max",
            "estimated_size_reduction": "30-50%"
        },
        ("MP4", "Web Optimized"): {
            "codec": "H.264",
            "bitrate": "2000kbps",
            "resolution": "720p",
            "estimated_size_reduction": "60-70%"
        },
        ("WebM", "High Quality"): {
            "codec": "VP9",
            "bitrate": "4000kbps",
            "resolution": "original",
            "estimated_size_reduction": "20-30%"
        },
        ("GIF", "Web Optimized"): {
            "codec": "GIF",
            "frame_rate": "10fps",
            "resolution": "480p max",
            "estimated_size_reduction": "80-90%"
        }
    }

    settings = conversion_settings.get((output_format, compression), {
        "codec": "Auto",
        "bitrate": "Auto",
        "resolution": "Auto",
        "estimated_size_reduction": "Variable"
    })

    return {
        "input_format": uploaded_file.type,
        "output_format": output_format,
        "compression_level": compression,
        "conversion_settings": settings,
        "estimated_processing_time": "2-10 minutes",
        "file_size_estimate": settings["estimated_size_reduction"],
        "quality_notes": f"{compression} compression will be applied",
        "status": "Configuration ready for processing"
    }


def create_word_cloud(text, shape, color_scheme, max_words):
    """Create word cloud visualization"""

    if not text.strip():
        # Create placeholder word cloud
        text = "social media marketing content strategy engagement"

    # Color schemes
    color_schemes = {
        "Viridis": ["#440154", "#31688e", "#35b779", "#fde725"],
        "Plasma": ["#0d0887", "#7e03a8", "#cc4778", "#f89441", "#f0f921"],
        "Inferno": ["#000004", "#420a68", "#932667", "#dd513a", "#fca50a"],
        "Cool": ["#0066cc", "#0080ff", "#3399ff", "#66b3ff", "#99ccff"],
        "Warm": ["#ff3300", "#ff6600", "#ff9900", "#ffcc00", "#ffff00"]
    }

    colors = color_schemes.get(color_scheme, color_schemes["Viridis"])

    def color_func(*args, **kwargs):
        return random.choice(colors)

    # Create word cloud
    wordcloud = WordCloud(
        width=800,
        height=400,
        background_color='white',
        max_words=max_words,
        color_func=color_func,
        relative_scaling=0.5,
        random_state=42
    ).generate(text)

    # Convert to PIL Image
    img_array = wordcloud.to_array()
    image = Image.fromarray(img_array)

    return image


def create_typography_preview(text, font_category, font_weight, font_style, text_color, background_color):
    """Create typography preview image"""

    # Create image
    img = Image.new('RGB', (600, 200), background_color)
    draw = ImageDraw.Draw(img)

    # Font selection based on category (using default fonts)
    try:
        if font_category == "Sans-serif":
            if font_weight == "Bold":
                font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
            else:
                font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 36)
        elif font_category == "Serif":
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 36)
        elif font_category == "Monospace":
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 36)
        else:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 36)
    except:
        font = ImageFont.load_default()

    # Calculate text position (center)
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = (600 - text_width) // 2
    y = (200 - text_height) // 2

    # Draw text
    draw.text((x, y), text, fill=text_color, font=font)

    # Add font info
    info_text = f"{font_category} | {font_weight} | {font_style}"
    try:
        info_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
    except:
        info_font = ImageFont.load_default()

    draw.text((10, 10), info_text, fill=text_color, font=info_font)

    return img


def get_optimal_media_sizes(platform, content_type):
    """Get optimal media dimensions for different platforms"""

    size_specifications = {
        "Instagram": {
            "Feed Post": {
                "square": {"width": 1080, "height": 1080, "aspect_ratio": "1:1", "use_case": "Standard feed posts"},
                "portrait": {"width": 1080, "height": 1350, "aspect_ratio": "4:5",
                             "use_case": "Vertical posts with more space"},
                "landscape": {"width": 1080, "height": 608, "aspect_ratio": "1.91:1",
                              "use_case": "Wide landscape posts"}
            },
            "Story": {
                "standard": {"width": 1080, "height": 1920, "aspect_ratio": "9:16", "use_case": "Instagram Stories"}
            },
            "Profile Picture": {
                "standard": {"width": 320, "height": 320, "aspect_ratio": "1:1", "use_case": "Profile avatar"}
            },
            "Video": {
                "square": {"width": 1080, "height": 1080, "aspect_ratio": "1:1", "use_case": "Feed video posts"},
                "vertical": {"width": 1080, "height": 1920, "aspect_ratio": "9:16", "use_case": "Story videos, Reels"}
            }
        },
        "Facebook": {
            "Feed Post": {
                "landscape": {"width": 1200, "height": 630, "aspect_ratio": "1.91:1",
                              "use_case": "Link previews, shared images"},
                "square": {"width": 1200, "height": 1200, "aspect_ratio": "1:1", "use_case": "Standard posts"}
            },
            "Cover Photo": {
                "desktop": {"width": 1640, "height": 859, "aspect_ratio": "1.91:1", "use_case": "Page cover photo"},
                "mobile": {"width": 640, "height": 360, "aspect_ratio": "16:9", "use_case": "Mobile cover display"}
            },
            "Profile Picture": {
                "standard": {"width": 400, "height": 400, "aspect_ratio": "1:1", "use_case": "Profile avatar"}
            },
            "Video": {
                "landscape": {"width": 1280, "height": 720, "aspect_ratio": "16:9", "use_case": "Landscape videos"},
                "square": {"width": 1080, "height": 1080, "aspect_ratio": "1:1", "use_case": "Square videos"}
            }
        },
        "Twitter": {
            "Feed Post": {
                "landscape": {"width": 1200, "height": 675, "aspect_ratio": "16:9", "use_case": "Single image tweets"},
                "portrait": {"width": 1080, "height": 1350, "aspect_ratio": "4:5", "use_case": "Vertical images"}
            },
            "Cover Photo": {
                "standard": {"width": 1500, "height": 500, "aspect_ratio": "3:1", "use_case": "Profile header"}
            },
            "Profile Picture": {
                "standard": {"width": 400, "height": 400, "aspect_ratio": "1:1", "use_case": "Profile avatar"}
            },
            "Video": {
                "landscape": {"width": 1280, "height": 720, "aspect_ratio": "16:9", "use_case": "Video tweets"},
                "square": {"width": 720, "height": 720, "aspect_ratio": "1:1", "use_case": "Square videos"}
            }
        },
        "LinkedIn": {
            "Feed Post": {
                "landscape": {"width": 1200, "height": 627, "aspect_ratio": "1.91:1",
                              "use_case": "Article link previews"},
                "square": {"width": 1080, "height": 1080, "aspect_ratio": "1:1", "use_case": "Standard posts"}
            },
            "Cover Photo": {
                "personal": {"width": 1584, "height": 396, "aspect_ratio": "4:1",
                             "use_case": "Personal profile banner"},
                "company": {"width": 1192, "height": 220, "aspect_ratio": "5.4:1", "use_case": "Company page banner"}
            },
            "Profile Picture": {
                "standard": {"width": 400, "height": 400, "aspect_ratio": "1:1", "use_case": "Professional headshot"}
            }
        },
        "TikTok": {
            "Video": {
                "standard": {"width": 1080, "height": 1920, "aspect_ratio": "9:16", "use_case": "TikTok videos"},
                "square": {"width": 1080, "height": 1080, "aspect_ratio": "1:1", "use_case": "Square format videos"}
            },
            "Profile Picture": {
                "standard": {"width": 200, "height": 200, "aspect_ratio": "1:1", "use_case": "Profile avatar"}
            }
        },
        "YouTube": {
            "Video": {
                "standard": {"width": 1920, "height": 1080, "aspect_ratio": "16:9",
                             "use_case": "Standard YouTube videos"},
                "shorts": {"width": 1080, "height": 1920, "aspect_ratio": "9:16", "use_case": "YouTube Shorts"}
            },
            "Cover Photo": {
                "channel_art": {"width": 2560, "height": 1440, "aspect_ratio": "16:9", "use_case": "Channel banner"}
            },
            "Profile Picture": {
                "standard": {"width": 800, "height": 800, "aspect_ratio": "1:1", "use_case": "Channel avatar"}
            }
        }
    }

    platform_sizes = size_specifications.get(platform, {})
    content_sizes = platform_sizes.get(content_type, {})

    if not content_sizes:
        # Default sizes if not found
        content_sizes = {
            "standard": {"width": 1080, "height": 1080, "aspect_ratio": "1:1", "use_case": "Standard format"}
        }

    return content_sizes


def create_social_media_backup(platforms, data_types, export_format):
    """Create backup configuration for social media data"""

    backup_id = hashlib.md5(f"{datetime.datetime.now()}{platforms}{data_types}".encode()).hexdigest()[:12]

    # Estimate data sizes and processing time
    data_size_estimates = {
        "Posts": "50-200 MB",
        "Comments": "10-50 MB",
        "Messages": "20-100 MB",
        "Followers": "5-20 MB",
        "Analytics": "1-10 MB",
        "Media Files": "500 MB - 5 GB"
    }

    platform_complexities = {
        "Instagram": "High - Requires special API access",
        "Facebook": "Medium - Standard Graph API",
        "Twitter": "Medium - Twitter API v2",
        "LinkedIn": "Low - Basic API access",
        "TikTok": "High - Limited API access",
        "YouTube": "Medium - YouTube Data API"
    }

    total_estimated_size = "Variable"
    if "Media Files" in data_types:
        total_estimated_size = "1-10 GB"
    else:
        total_estimated_size = "100 MB - 1 GB"

    processing_time = len(platforms) * len(data_types) * 10  # minutes

    backup_config = {
        "backup_id": backup_id,
        "created_at": datetime.datetime.now().isoformat(),
        "platforms": platforms,
        "data_types": data_types,
        "export_format": export_format,
        "estimated_size": total_estimated_size,
        "estimated_processing_time": f"{processing_time} minutes",
        "platform_complexities": {platform: platform_complexities.get(platform, "Medium") for platform in platforms},
        "data_size_breakdown": {dtype: data_size_estimates.get(dtype, "Unknown") for dtype in data_types},
        "export_specifications": {
            "JSON": "Machine-readable format with full data structure",
            "CSV": "Spreadsheet-friendly format for posts and analytics",
            "PDF Report": "Human-readable summary report",
            "ZIP Archive": "Complete package with all data and media files"
        }.get(export_format, "Standard export format"),
        "delivery_method": "Email notification with download links",
        "retention_period": "30 days",
        "privacy_notes": "All data is encrypted during processing and transfer",
        "api_requirements": [f"{platform} API access" for platform in platforms],
        "status": "Queued for processing"
    }

    return backup_config


def check_privacy_settings(platform, concerns):
    """Check privacy settings and provide recommendations"""

    privacy_checks = {
        "Instagram": {
            "Public Profile": {
                "secure": False,
                "description": "Profile is publicly visible",
                "recommendation": "Consider switching to private account for better privacy control"
            },
            "Location Sharing": {
                "secure": True,
                "description": "Location sharing is managed per post",
                "recommendation": "Continue being selective about location sharing"
            },
            "Contact Sync": {
                "secure": False,
                "description": "Contact syncing may share your information",
                "recommendation": "Disable contact syncing in privacy settings"
            },
            "Data Collection": {
                "secure": False,
                "description": "Extensive data collection for advertising",
                "recommendation": "Review ad preferences and limit data sharing"
            },
            "Third-party Apps": {
                "secure": True,
                "description": "Limited third-party app connections",
                "recommendation": "Regularly review connected apps and revoke unnecessary access"
            }
        },
        "Facebook": {
            "Public Profile": {
                "secure": False,
                "description": "Profile information may be publicly searchable",
                "recommendation": "Adjust privacy settings to limit public visibility"
            },
            "Location Sharing": {
                "secure": False,
                "description": "Location tracking is often enabled by default",
                "recommendation": "Disable location history and location sharing"
            },
            "Contact Sync": {
                "secure": False,
                "description": "Contact importing shares data with Facebook",
                "recommendation": "Disable contact syncing and delete uploaded contacts"
            },
            "Data Collection": {
                "secure": False,
                "description": "Extensive data collection across Facebook family of apps",
                "recommendation": "Limit ad targeting and off-Facebook activity tracking"
            },
            "Third-party Apps": {
                "secure": False,
                "description": "Many third-party apps have broad permissions",
                "recommendation": "Review and remove unnecessary app permissions regularly"
            }
        },
        "Twitter": {
            "Public Profile": {
                "secure": False,
                "description": "Tweets are public by default",
                "recommendation": "Enable protected tweets for privacy"
            },
            "Location Sharing": {
                "secure": True,
                "description": "Location sharing is opt-in",
                "recommendation": "Keep location sharing disabled unless necessary"
            },
            "Contact Sync": {
                "secure": True,
                "description": "Contact sync is optional",
                "recommendation": "Avoid syncing contacts to protect others' privacy"
            },
            "Data Collection": {
                "secure": False,
                "description": "Data collection for advertising and recommendations",
                "recommendation": "Disable personalized ads and data sharing"
            },
            "Third-party Apps": {
                "secure": True,
                "description": "App permissions are generally limited",
                "recommendation": "Review connected apps monthly"
            }
        },
        "LinkedIn": {
            "Public Profile": {
                "secure": True,
                "description": "Professional visibility is part of the platform's purpose",
                "recommendation": "Adjust public profile settings to show only necessary information"
            },
            "Location Sharing": {
                "secure": True,
                "description": "Location is mainly for job matching",
                "recommendation": "Keep location general (city level) rather than specific"
            },
            "Contact Sync": {
                "secure": False,
                "description": "Contact importing for network building",
                "recommendation": "Be selective about contact imports"
            },
            "Data Collection": {
                "secure": True,
                "description": "Professional data collection is transparent",
                "recommendation": "Review data usage for advertising preferences"
            },
            "Third-party Apps": {
                "secure": True,
                "description": "Limited third-party integrations",
                "recommendation": "Regularly audit connected applications"
            }
        }
    }

    platform_checks = privacy_checks.get(platform, {})

    # Filter based on user concerns
    relevant_checks = {}
    for concern in concerns:
        if concern in platform_checks:
            relevant_checks[concern] = platform_checks[concern]

    # If no specific concerns, return all checks
    if not relevant_checks:
        relevant_checks = platform_checks

    return relevant_checks


def shorten_url(long_url, custom_alias, track_clicks):
    """Generate shortened URL with tracking capabilities"""

    # Generate short URL identifier
    if custom_alias:
        short_id = custom_alias
    else:
        # Generate random short ID
        characters = string.ascii_letters + string.digits
        short_id = ''.join(random.choice(characters) for _ in range(6))

    short_url = f"https://short.ly/{short_id}"

    # Create URL data
    url_data = {
        "original_url": long_url,
        "short_url": short_url,
        "short_id": short_id,
        "custom_alias": custom_alias if custom_alias else None,
        "created_date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "click_tracking": track_clicks,
        "total_clicks": 0,
        "unique_clicks": 0,
        "status": "active",
        "expiry_date": None,
        "creator_ip": "192.168.1.1",  # Placeholder
        "qr_code_available": True
    }

    return url_data


def create_bio_link_page(title, description, links_data):
    """Create bio link page configuration"""

    page_id = hashlib.md5(f"{title}{datetime.datetime.now()}".encode()).hexdigest()[:8]

    bio_page = {
        "page_id": page_id,
        "url": f"https://biolinks.ly/{page_id}",
        "title": title,
        "description": description,
        "created_at": datetime.datetime.now().isoformat(),
        "links": [],
        "customization": {
            "theme": "modern",
            "background_color": "#ffffff",
            "text_color": "#333333",
            "button_style": "rounded",
            "font_family": "Inter"
        },
        "analytics": {
            "total_views": 0,
            "link_clicks": {},
            "tracking_enabled": True
        },
        "seo": {
            "meta_title": title,
            "meta_description": description[:160],
            "og_image": None
        }
    }

    # Process links
    for i, link_data in enumerate(links_data):
        link_id = f"link_{i + 1}"
        processed_link = {
            "id": link_id,
            "title": link_data["title"],
            "url": link_data["url"],
            "position": i + 1,
            "enabled": True,
            "click_count": 0,
            "icon": None,
            "style": {
                "background_color": "#007bff",
                "text_color": "#ffffff",
                "border_radius": "8px"
            }
        }
        bio_page["links"].append(processed_link)
        bio_page["analytics"]["link_clicks"][link_id] = 0

    return bio_page


def generate_qr_code(data, size, color, bg_color):
    """Generate QR code with customization"""

    # Parse size
    size_map = {
        "Small (200x200)": 200,
        "Medium (400x400)": 400,
        "Large (600x600)": 600
    }
    qr_size = size_map.get(size, 400)

    # Create QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    # Create QR code image
    qr_img = qr.make_image(fill_color=color, back_color=bg_color)

    # Resize to specified size
    qr_img = qr_img.resize((qr_size, qr_size), Image.Resampling.LANCZOS)

    return qr_img


def get_link_analytics(link):
    """Get analytics for shortened link"""

    # Simulate analytics data
    base_clicks = random.randint(50, 500)
    unique_ratio = random.uniform(0.6, 0.9)

    analytics = {
        "link": link,
        "total_clicks": base_clicks,
        "unique_clicks": int(base_clicks * unique_ratio),
        "ctr": round(random.uniform(2.5, 8.5), 1),
        "created_date": "2025-01-01",
        "last_clicked": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "top_countries": {
            "United States": random.randint(20, 40),
            "United Kingdom": random.randint(10, 25),
            "Canada": random.randint(8, 20),
            "Germany": random.randint(5, 15),
            "Australia": random.randint(3, 12)
        },
        "top_referrers": {
            "Direct": random.randint(30, 50),
            "Twitter": random.randint(15, 30),
            "Facebook": random.randint(10, 25),
            "Instagram": random.randint(5, 20),
            "LinkedIn": random.randint(3, 15)
        },
        "devices": {
            "Mobile": random.randint(60, 80),
            "Desktop": random.randint(15, 35),
            "Tablet": random.randint(5, 15)
        },
        "hourly_distribution": {str(hour): random.randint(1, 20) for hour in range(24)}
    }

    return analytics


def create_link_analytics_chart(analytics):
    """Create link analytics visualization"""

    from plotly.subplots import make_subplots

    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Clicks by Country', 'Traffic Sources', 'Device Types', 'Hourly Distribution'),
        specs=[[{"type": "bar"}, {"type": "pie"}],
               [{"type": "pie"}, {"type": "bar"}]]
    )

    # Country distribution
    countries = list(analytics['top_countries'].keys())
    country_clicks = list(analytics['top_countries'].values())

    fig.add_trace(
        go.Bar(x=countries, y=country_clicks, marker_color='#3498db', name='Countries'),
        row=1, col=1
    )

    # Referrer distribution
    fig.add_trace(
        go.Pie(labels=list(analytics['top_referrers'].keys()),
               values=list(analytics['top_referrers'].values()),
               name='Referrers'),
        row=1, col=2
    )

    # Device distribution
    fig.add_trace(
        go.Pie(labels=list(analytics['devices'].keys()),
               values=list(analytics['devices'].values()),
               name='Devices'),
        row=2, col=1
    )

    # Hourly distribution
    hours = list(analytics['hourly_distribution'].keys())
    hourly_clicks = list(analytics['hourly_distribution'].values())

    fig.add_trace(
        go.Bar(x=hours, y=hourly_clicks, marker_color='#e74c3c', name='Hours'),
        row=2, col=2
    )

    fig.update_layout(height=600, showlegend=False, title_text="Link Analytics Dashboard")

    return fig


def optimize_links_for_platforms(original_link, platforms):
    """Optimize links for different social media platforms"""

    platform_optimizations = {
        "Instagram": {
            "optimized_url": f"{original_link}?utm_source=instagram&utm_medium=social&utm_campaign=bio_link",
            "format_tip": "Use link in bio or stories with UTM parameters for tracking"
        },
        "Facebook": {
            "optimized_url": f"{original_link}?utm_source=facebook&utm_medium=social&utm_campaign=post",
            "format_tip": "Include compelling preview text and image for better engagement"
        },
        "Twitter": {
            "optimized_url": f"{original_link}?utm_source=twitter&utm_medium=social&utm_campaign=tweet",
            "format_tip": "Consider using shortened URLs to save character space"
        },
        "LinkedIn": {
            "optimized_url": f"{original_link}?utm_source=linkedin&utm_medium=social&utm_campaign=professional",
            "format_tip": "Include professional context and industry-relevant hashtags"
        },
        "TikTok": {
            "optimized_url": f"{original_link}?utm_source=tiktok&utm_medium=social&utm_campaign=video",
            "format_tip": "Use link in bio; direct links in videos not clickable"
        }
    }

    optimized_links = {}
    for platform in platforms:
        if platform in platform_optimizations:
            optimized_links[platform] = platform_optimizations[platform]

    return optimized_links


def setup_link_retargeting(campaign_name, target_url, platforms):
    """Setup link retargeting configuration"""

    campaign_id = hashlib.md5(f"{campaign_name}{target_url}".encode()).hexdigest()[:10]

    retargeting_config = {
        "campaign_id": campaign_id,
        "campaign_name": campaign_name,
        "target_url": target_url,
        "created_at": datetime.datetime.now().isoformat(),
        "platforms": platforms,
        "tracking_pixels": {},
        "audience_settings": {
            "retention_period": "180 days",
            "minimum_audience_size": 100,
            "exclusions": ["existing_customers", "recent_converters"]
        },
        "conversion_tracking": {
            "primary_goal": "page_view",
            "secondary_goals": ["engagement", "signup", "purchase"],
            "attribution_window": "28 days"
        }
    }

    # Platform-specific configurations
    platform_configs = {
        "Facebook Pixel": {
            "pixel_id": f"fb_{random.randint(100000000000000, 999999999999999)}",
            "events": ["PageView", "ViewContent", "AddToCart", "Purchase"],
            "implementation": "Standard pixel code with custom parameters"
        },
        "Google Analytics": {
            "tracking_id": f"UA-{random.randint(100000000, 999999999)}-1",
            "events": ["page_view", "scroll", "click", "download"],
            "implementation": "Enhanced ecommerce tracking enabled"
        },
        "Twitter Pixel": {
            "pixel_id": f"tw_{random.randint(10000, 99999)}",
            "events": ["PageView", "Purchase", "Signup"],
            "implementation": "Universal website tag with conversion tracking"
        },
        "LinkedIn Insight": {
            "partner_id": f"li_{random.randint(1000000, 9999999)}",
            "events": ["PageView", "Lead", "Purchase"],
            "implementation": "Insight tag with conversion tracking"
        }
    }

    for platform in platforms:
        if platform in platform_configs:
            retargeting_config["tracking_pixels"][platform] = platform_configs[platform]

    return retargeting_config


def build_utm_url(base_url, source, medium, campaign, term="", content=""):
    """Build URL with UTM parameters"""

    utm_params = {
        "utm_source": source,
        "utm_medium": medium,
        "utm_campaign": campaign
    }

    if term:
        utm_params["utm_term"] = term
    if content:
        utm_params["utm_content"] = content

    # Build URL
    separator = "&" if "?" in base_url else "?"
    param_string = "&".join([f"{key}={value}" for key, value in utm_params.items() if value])

    utm_url = f"{base_url}{separator}{param_string}"

    return utm_url
