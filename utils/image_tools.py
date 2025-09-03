from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import io
import numpy as np
import cv2


def create_logo(text, color, size):
    """Create a simple text-based logo"""
    # Create image with transparent background
    img = Image.new('RGBA', (size * 2, size), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)

    # Try to use a default font, fallback to basic if not available
    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size // 4)
    except:
        font = ImageFont.load_default()

    # Get text size
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # Center text
    x = (img.width - text_width) // 2
    y = (img.height - text_height) // 2

    # Draw text with shadow effect
    draw.text((x + 2, y + 2), text, fill=(0, 0, 0, 128), font=font)  # Shadow
    draw.text((x, y), text, fill=color, font=font)

    return img


def create_banner(text, platform, template):
    """Create social media banner"""
    # Platform dimensions
    dimensions = {
        "Facebook": (1200, 630),
        "Twitter": (1500, 500),
        "LinkedIn": (1584, 396),
        "Instagram": (1080, 1080)
    }

    size = dimensions.get(platform, (1200, 630))

    # Template colors
    template_colors = {
        "Modern": ("#4A90E2", "#FFFFFF"),
        "Classic": ("#2C3E50", "#ECF0F1"),
        "Minimalist": ("#FFFFFF", "#2C3E50"),
        "Bold": ("#E74C3C", "#FFFFFF")
    }

    bg_color, text_color = template_colors.get(template,
                                               ("#4A90E2", "#FFFFFF"))

    # Create banner
    img = Image.new('RGB', size, bg_color)
    draw = ImageDraw.Draw(img)

    # Add text
    try:
        font_size = min(size) // 15
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()

    # Center text
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = (size[0] - text_width) // 2
    y = (size[1] - text_height) // 2

    draw.text((x, y), text, fill=text_color, font=font)

    return img


def create_infographic(title, labels, values):
    """Create simple infographic with pie chart"""
    img = Image.new('RGB', (800, 600), '#FFFFFF')
    draw = ImageDraw.Draw(img)

    # Title
    try:
        title_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
        label_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
    except:
        title_font = ImageFont.load_default()
        label_font = ImageFont.load_default()

    # Draw title
    title_bbox = draw.textbbox((0, 0), title, font=title_font)
    title_width = title_bbox[2] - title_bbox[0]
    draw.text(((800 - title_width) // 2, 20),
              title,
              fill='#2C3E50',
              font=title_font)

    # Simple bar chart representation
    colors = ['#3498DB', '#E74C3C', '#2ECC71', '#F39C12', '#9B59B6']

    max_value = max(values)
    chart_height = 300
    bar_width = 80
    chart_start_y = 100

    for i, (label, value) in enumerate(zip(labels, values)):
        color = colors[i % len(colors)]

        # Calculate bar height
        bar_height = (value / max_value) * chart_height

        # Bar position
        x = 100 + i * (bar_width + 20)
        y = chart_start_y + chart_height - bar_height

        # Draw bar
        draw.rectangle([x, y, x + bar_width, chart_start_y + chart_height],
                       fill=color)

        # Draw value on top
        value_text = str(value)
        value_bbox = draw.textbbox((0, 0), value_text, font=label_font)
        value_width = value_bbox[2] - value_bbox[0]
        draw.text((x + (bar_width - value_width) // 2, y - 25),
                  value_text,
                  fill='#2C3E50',
                  font=label_font)

        # Draw label at bottom
        label_bbox = draw.textbbox((0, 0), label, font=label_font)
        label_width = label_bbox[2] - label_bbox[0]
        draw.text((x + (bar_width - label_width) // 2,
                   chart_start_y + chart_height + 10),
                  label,
                  fill='#2C3E50',
                  font=label_font)

    return img


def create_poster(title, subtitle, date, style):
    """Create event poster"""
    img = Image.new('RGB', (600, 800), '#FFFFFF')
    draw = ImageDraw.Draw(img)

    # Style configurations
    style_configs = {
        "Professional": {
            "bg": "#2C3E50",
            "accent": "#3498DB",
            "text": "#FFFFFF"
        },
        "Creative": {
            "bg": "#8E44AD",
            "accent": "#F39C12",
            "text": "#FFFFFF"
        },
        "Minimalist": {
            "bg": "#FFFFFF",
            "accent": "#2C3E50",
            "text": "#2C3E50"
        },
        "Vibrant": {
            "bg": "#E74C3C",
            "accent": "#F1C40F",
            "text": "#FFFFFF"
        }
    }

    config = style_configs.get(style, style_configs["Professional"])

    # Background
    img = Image.new('RGB', (600, 800), config["bg"])
    draw = ImageDraw.Draw(img)

    # Add accent rectangle
    draw.rectangle([50, 100, 550, 200], fill=config["accent"])

    # Fonts
    try:
        title_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
        subtitle_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
        date_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
        date_font = ImageFont.load_default()

    # Title
    title_bbox = draw.textbbox((0, 0), title, font=title_font)
    title_width = title_bbox[2] - title_bbox[0]
    draw.text(((600 - title_width) // 2, 130),
              title,
              fill=config["text"],
              font=title_font)

    # Subtitle
    subtitle_bbox = draw.textbbox((0, 0), subtitle, font=subtitle_font)
    subtitle_width = subtitle_bbox[2] - subtitle_bbox[0]
    draw.text(((600 - subtitle_width) // 2, 300),
              subtitle,
              fill=config["text"],
              font=subtitle_font)

    # Date
    date_bbox = draw.textbbox((0, 0), date, font=date_font)
    date_width = date_bbox[2] - date_bbox[0]
    draw.text(((600 - date_width) // 2, 500),
              date,
              fill=config["accent"],
              font=date_font)

    return img


def create_quote_card(quote, author, bg_color):
    """Create inspirational quote card"""
    img = Image.new('RGB', (800, 600), bg_color)
    draw = ImageDraw.Draw(img)

    # Fonts
    try:
        quote_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf", 32)
        author_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
    except:
        quote_font = ImageFont.load_default()
        author_font = ImageFont.load_default()

    # Text color (white for dark backgrounds, dark for light backgrounds)
    text_color = '#FFFFFF' if sum(
        int(bg_color[i:i + 2], 16) for i in (1, 3, 5)) < 384 else '#2C3E50'

    # Quote marks
    draw.text((100, 150),
              '"',
              fill=text_color,
              font=ImageFont.truetype(
                  "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 72)
              if True else ImageFont.load_default())

    # Quote text (wrap text)
    words = quote.split()
    lines = []
    current_line = []

    for word in words:
        test_line = ' '.join(current_line + [word])
        bbox = draw.textbbox((0, 0), test_line, font=quote_font)
        if bbox[2] - bbox[0] < 600:  # Max width
            current_line.append(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
                current_line = [word]

    if current_line:
        lines.append(' '.join(current_line))

    # Draw quote lines
    y_offset = 200
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=quote_font)
        line_width = bbox[2] - bbox[0]
        draw.text(((800 - line_width) // 2, y_offset),
                  line,
                  fill=text_color,
                  font=quote_font)
        y_offset += 50

    # Author
    author_text = f"— {author}"
    author_bbox = draw.textbbox((0, 0), author_text, font=author_font)
    author_width = author_bbox[2] - author_bbox[0]
    draw.text(((800 - author_width) // 2, y_offset + 30),
              author_text,
              fill=text_color,
              font=author_font)

    return img


def create_thumbnail(title, subtitle, style):
    """Create YouTube thumbnail"""
    img = Image.new('RGB', (1280, 720), '#000000')
    draw = ImageDraw.Draw(img)

    # Style configurations
    style_configs = {
        "Gaming": {
            "bg": "#8E44AD",
            "accent": "#F39C12",
            "text": "#FFFFFF"
        },
        "Tech": {
            "bg": "#2C3E50",
            "accent": "#3498DB",
            "text": "#FFFFFF"
        },
        "Lifestyle": {
            "bg": "#E91E63",
            "accent": "#FFFFFF",
            "text": "#FFFFFF"
        },
        "Business": {
            "bg": "#34495E",
            "accent": "#1ABC9C",
            "text": "#FFFFFF"
        },
        "Education": {
            "bg": "#3498DB",
            "accent": "#F1C40F",
            "text": "#FFFFFF"
        }
    }

    config = style_configs.get(style, style_configs["Tech"])

    # Background gradient effect
    img = Image.new('RGB', (1280, 720), config["bg"])
    draw = ImageDraw.Draw(img)

    # Add accent elements
    draw.ellipse([1000, 100, 1200, 300], fill=config["accent"])
    draw.rectangle([50, 50, 250, 150], fill=config["accent"])

    # Fonts
    try:
        title_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 64)
        subtitle_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()

    # Title (center)
    title_bbox = draw.textbbox((0, 0), title, font=title_font)
    title_width = title_bbox[2] - title_bbox[0]
    draw.text(((1280 - title_width) // 2, 250),
              title,
              fill=config["text"],
              font=title_font)

    # Subtitle
    if subtitle:
        subtitle_bbox = draw.textbbox((0, 0), subtitle, font=subtitle_font)
        subtitle_width = subtitle_bbox[2] - subtitle_bbox[0]
        draw.text(((1280 - subtitle_width) // 2, 350),
                  subtitle,
                  fill=config["accent"],
                  font=subtitle_font)

    return img


def edit_photo(image, brightness, contrast, saturation):
    """Apply basic photo edits"""
    # Brightness
    enhancer = ImageEnhance.Brightness(image)
    image = enhancer.enhance(brightness)

    # Contrast
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(contrast)

    # Saturation
    enhancer = ImageEnhance.Color(image)
    image = enhancer.enhance(saturation)

    return image


def simulate_background_removal(image):
    """Simulate background removal effect"""
    # Convert to RGBA
    image = image.convert('RGBA')

    # Create a simple mask effect (this is a simulation)
    # In production, you would use AI models like rembg or commercial APIs

    # Add some transparency around edges to simulate background removal
    width, height = image.size
    mask = Image.new('L', (width, height), 0)
    draw = ImageDraw.Draw(mask)

    # Create elliptical mask (simulate subject detection)
    margin = min(width, height) // 6
    draw.ellipse([margin, margin, width - margin, height - margin], fill=255)

    # Apply mask
    image.putalpha(mask)

    return image


def create_photo_collage(images, layout):
    """Create photo collage"""
    if len(images) < 2:
        return images[0] if images else Image.new('RGB', (400, 400), '#FFFFFF')

    # Resize images to same height
    target_height = 300
    resized_images = []

    for img in images:
        aspect_ratio = img.width / img.height
        new_width = int(target_height * aspect_ratio)
        resized_img = img.resize((new_width, target_height))
        resized_images.append(resized_img)

    if layout == "Grid":
        # Simple grid layout
        cols = int(len(resized_images)**0.5) + 1
        rows = (len(resized_images) + cols - 1) // cols

        cell_width = max(img.width for img in resized_images)
        cell_height = max(img.height for img in resized_images)

        collage_width = cols * cell_width
        collage_height = rows * cell_height

        collage = Image.new('RGB', (collage_width, collage_height), '#FFFFFF')

        for i, img in enumerate(resized_images):
            row = i // cols
            col = i % cols
            x = col * cell_width
            y = row * cell_height
            collage.paste(img, (x, y))

        return collage

    else:  # Simple horizontal layout for other types
        total_width = sum(img.width for img in resized_images)
        collage = Image.new('RGB', (total_width, target_height), '#FFFFFF')

        x_offset = 0
        for img in resized_images:
            collage.paste(img, (x_offset, 0))
            x_offset += img.width

        return collage


def create_meme(template, top_text, bottom_text):
    """Create meme with template"""
    # Create a simple meme background
    img = Image.new('RGB', (500, 500), '#FFFFFF')
    draw = ImageDraw.Draw(img)

    # Draw template representation (simplified)
    template_colors = {
        "Drake Pointing": "#4A90E2",
        "Distracted Boyfriend": "#E74C3C",
        "Woman Yelling at Cat": "#F39C12",
        "Two Buttons": "#2ECC71",
        "This is Fine": "#E67E22",
        "Galaxy Brain": "#9B59B6"
    }

    bg_color = template_colors.get(template, "#95A5A6")
    draw.rectangle([0, 0, 500, 500], fill=bg_color)

    # Add template label
    try:
        template_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
        text_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 32)
    except:
        template_font = ImageFont.load_default()
        text_font = ImageFont.load_default()

    # Template name
    draw.text((10, 10), template, fill='#FFFFFF', font=template_font)

    # Top text
    if top_text:
        bbox = draw.textbbox((0, 0), top_text, font=text_font)
        text_width = bbox[2] - bbox[0]
        draw.text(((500 - text_width) // 2, 50),
                  top_text,
                  fill='#FFFFFF',
                  font=text_font)

    # Bottom text
    if bottom_text:
        bbox = draw.textbbox((0, 0), bottom_text, font=text_font)
        text_width = bbox[2] - bbox[0]
        draw.text(((500 - text_width) // 2, 400),
                  bottom_text,
                  fill='#FFFFFF',
                  font=text_font)

    return img


def apply_image_filter(image, filter_type):
    """Apply Instagram-style filters"""
    if filter_type == "Black & White":
        return image.convert('L').convert('RGB')

    elif filter_type == "Sepia":
        # Convert to sepia
        pixels = image.load()
        width, height = image.size

        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y][:3]

                # Sepia formula
                tr = int(0.393 * r + 0.769 * g + 0.189 * b)
                tg = int(0.349 * r + 0.686 * g + 0.168 * b)
                tb = int(0.272 * r + 0.534 * g + 0.131 * b)

                pixels[x, y] = (min(255, tr), min(255, tg), min(255, tb))

        return image

    elif filter_type == "Vintage":
        # Vintage effect
        enhancer = ImageEnhance.Color(image)
        image = enhancer.enhance(0.8)  # Reduce saturation

        enhancer = ImageEnhance.Brightness(image)
        image = enhancer.enhance(0.9)  # Slightly darker

        return image

    elif filter_type == "Warm":
        # Warm filter
        pixels = image.load()
        width, height = image.size

        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y][:3]
                # Add warm tint
                r = min(255, int(r * 1.1))
                g = min(255, int(g * 1.05))
                pixels[x, y] = (r, g, b)

        return image

    elif filter_type == "Cool":
        # Cool filter
        pixels = image.load()
        width, height = image.size

        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y][:3]
                # Add cool tint
                b = min(255, int(b * 1.1))
                g = min(255, int(g * 1.05))
                pixels[x, y] = (r, g, b)

        return image

    elif filter_type == "High Contrast":
        enhancer = ImageEnhance.Contrast(image)
        return enhancer.enhance(1.5)

    elif filter_type == "Soft":
        return image.filter(ImageFilter.BLUR)

    return image


def add_watermark(image, text, position, opacity):
    """Add watermark to image"""
    # Create watermark
    watermark = Image.new('RGBA', image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(watermark)

    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
    except:
        font = ImageFont.load_default()

    # Calculate position
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    positions = {
        "Bottom Right":
        (image.width - text_width - 20, image.height - text_height - 20),
        "Bottom Left": (20, image.height - text_height - 20),
        "Top Right": (image.width - text_width - 20, 20),
        "Top Left": (20, 20),
        "Center":
        ((image.width - text_width) // 2, (image.height - text_height) // 2)
    }

    x, y = positions.get(position, positions["Bottom Right"])

    # Draw watermark with opacity
    alpha = int(255 * opacity)
    draw.text((x, y), text, fill=(255, 255, 255, alpha), font=font)

    # Composite with original image
    if image.mode != 'RGBA':
        image = image.convert('RGBA')

    watermarked = Image.alpha_composite(image, watermark)
    return watermarked.convert('RGB')
