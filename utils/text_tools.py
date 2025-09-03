import re
import random
from textblob import TextBlob
import hashlib
from datetime import datetime, timedelta
import json


def generate_social_caption(topic, tone, length, include_hashtags=True):
    """Generate engaging social media captions"""

    # Tone-based templates
    tone_templates = {
        "Professional": [
            "Excited to share insights about {topic}. Here's what we've learned:",
            "Industry update on {topic} - key takeaways for professionals:",
            "Breaking down the latest developments in {topic}:"
        ],
        "Casual": [
            "Just discovered something cool about {topic}! 🤔",
            "Quick thoughts on {topic} - what do you think?",
            "Anyone else fascinated by {topic}? Let's discuss!"
        ],
        "Funny": [
            "Me trying to explain {topic} to my friends: 😅",
            "{topic} got me like... (insert confused face here)",
            "Plot twist: {topic} is actually pretty amazing"
        ],
        "Inspirational": [
            "{topic} reminds us that every challenge is an opportunity to grow.",
            "The beauty of {topic} lies in its potential to transform lives.",
            "Today's lesson from {topic}: never stop believing in possibilities."
        ],
        "Promotional": [
            "🚀 Exciting news about our {topic} offering!",
            "Ready to take your {topic} game to the next level?",
            "Limited time: discover how {topic} can transform your business."
        ]
    }

    # Select template based on tone
    templates = tone_templates.get(tone, tone_templates["Casual"])
    base_caption = random.choice(templates).format(topic=topic)

    # Extend based on length
    if length == "Medium (3-4 sentences)":
        extensions = [
            " This has been a game-changer for many professionals in the industry.",
            " The results speak for themselves, and the community response has been incredible.",
            " What started as a simple idea has evolved into something truly impactful."
        ]
        base_caption += random.choice(extensions)
        base_caption += " What are your thoughts on this?"

    elif length == "Long (5+ sentences)":
        extensions = [
            " This has been a game-changer for many professionals in the industry.",
            " The results speak for themselves, and the community response has been incredible.",
            " What started as a simple idea has evolved into something truly impactful.",
            " I've been following this trend for months, and the potential is enormous.",
            " The key is understanding how this applies to your specific situation."
        ]
        base_caption += " " + " ".join(random.sample(extensions, 3))
        base_caption += " Drop a comment below with your experience!"

    # Add hashtags if requested
    if include_hashtags:
        topic_words = topic.lower().split()
        hashtags = []

        # Generate relevant hashtags
        for word in topic_words:
            hashtags.append(f"#{word.replace(' ', '')}")

        # Add common engagement hashtags
        common_hashtags = ["#socialmedia", "#marketing", "#business", "#growth", "#success", "#tips"]
        hashtags.extend(random.sample(common_hashtags, 3))

        base_caption += "\n\n" + " ".join(hashtags[:10])

    return base_caption


def research_hashtags(keyword, count, hashtag_type):
    """Research and suggest relevant hashtags"""

    # Base hashtags for different categories
    hashtag_database = {
        "fitness": ["#fitness", "#workout", "#gym", "#health", "#fitlife", "#training", "#exercise", "#strength",
                    "#cardio", "#nutrition"],
        "food": ["#food", "#foodie", "#recipe", "#cooking", "#delicious", "#yummy", "#chef", "#restaurant", "#homemade",
                 "#tasty"],
        "travel": ["#travel", "#wanderlust", "#adventure", "#explore", "#vacation", "#tourism", "#destination",
                   "#journey", "#traveling", "#instatravel"],
        "business": ["#business", "#entrepreneur", "#marketing", "#success", "#growth", "#startup", "#leadership",
                     "#strategy", "#innovation", "#networking"],
        "tech": ["#technology", "#tech", "#innovation", "#digital", "#ai", "#software", "#coding", "#development",
                 "#startup", "#future"],
        "fashion": ["#fashion", "#style", "#ootd", "#trendy", "#fashionista", "#outfit", "#clothing", "#design",
                    "#model", "#beauty"]
    }

    # Find relevant base hashtags
    base_hashtags = []
    keyword_lower = keyword.lower()

    for category, tags in hashtag_database.items():
        if keyword_lower in category or category in keyword_lower:
            base_hashtags.extend(tags)
            break

    # If no specific category found, create generic ones
    if not base_hashtags:
        keyword_words = keyword_lower.split()
        for word in keyword_words:
            base_hashtags.append(f"#{word}")
            base_hashtags.append(f"#{word}life")
            base_hashtags.append(f"#{word}tips")

    # Generate hashtags based on type
    if hashtag_type == "Trending":
        # Add trending variations
        trending_suffixes = ["2025", "trend", "viral", "popular", "hot", "new"]
        for suffix in trending_suffixes:
            if len(base_hashtags) < count:
                base_hashtags.append(f"#{keyword.replace(' ', '')}{suffix}")

    elif hashtag_type == "Niche-specific":
        # Add very specific hashtags
        niche_suffixes = ["community", "expert", "professional", "advanced", "specialist", "guru"]
        for suffix in niche_suffixes:
            if len(base_hashtags) < count:
                base_hashtags.append(f"#{keyword.replace(' ', '')}{suffix}")

    elif hashtag_type == "Long-tail":
        # Create longer, more specific hashtags
        long_tail_variations = [
            f"#{keyword.replace(' ', '')}tips",
            f"#{keyword.replace(' ', '')}guide",
            f"#{keyword.replace(' ', '')}tutorial",
            f"#{keyword.replace(' ', '')}strategy",
            f"#{keyword.replace(' ', '')}secrets",
            f"#{keyword.replace(' ', '')}success"
        ]
        base_hashtags.extend(long_tail_variations)

    # Remove duplicates and return requested count
    unique_hashtags = list(set(base_hashtags))
    return unique_hashtags[:count]


def analyze_hashtags(hashtags):
    """Analyze hashtag performance and difficulty"""
    analysis_data = []

    for hashtag in hashtags:
        # Simulate analysis (in production, use real hashtag APIs)
        popularity_score = hash(hashtag) % 100
        difficulty_score = hash(hashtag + "difficulty") % 10 + 1
        engagement_rate = (hash(hashtag + "engagement") % 50 + 10) / 10

        analysis_data.append({
            "Hashtag": hashtag,
            "Popularity Score": popularity_score,
            "Difficulty (1-10)": difficulty_score,
            "Est. Engagement Rate": f"{engagement_rate:.1f}%",
            "Recommendation": "High" if popularity_score > 70 and difficulty_score < 6 else "Medium" if popularity_score > 40 else "Low"
        })

    return analysis_data


def generate_social_bio(name, profession, interests, platform):
    """Generate compelling social media bios"""

    interests_list = [interest.strip() for interest in interests.split(",")]

    # Platform-specific templates
    bio_templates = {
        "Instagram": [
            f"{profession} | {interests_list[0]} enthusiast\n✨ Sharing daily inspiration\n📧 Contact: {name.lower().replace(' ', '')}@email.com",
            f"🎯 {profession}\n💫 Passionate about {interests_list[0]} & {interests_list[1] if len(interests_list) > 1 else 'success'}\n👇 Check out my latest content",
            f"{name} | {profession}\n🌟 {interests_list[0]} • {interests_list[1] if len(interests_list) > 1 else 'Life'} • Growth\n💌 DM for collaborations"
        ],
        "Twitter": [
            f"{profession} sharing insights on {interests_list[0]} and {interests_list[1] if len(interests_list) > 1 else 'innovation'}. Always learning, always growing. 🚀",
            f"Professional {profession.lower()} | {interests_list[0]} enthusiast | Sharing what I learn along the way ✨",
            f"{name} - Your go-to for {profession.lower()} insights. Passionate about {interests_list[0]}. Let's connect! 🤝"
        ],
        "LinkedIn": [
            f"Experienced {profession} | Specializing in {interests_list[0]} and {interests_list[1] if len(interests_list) > 1 else 'strategic growth'} | Connecting professionals and sharing industry insights | Open to networking opportunities",
            f"{profession} with expertise in {interests_list[0]} | Passionate about driving results through {interests_list[1] if len(interests_list) > 1 else 'innovation'} | Available for consulting and speaking engagements",
            f"Senior {profession} | Expert in {interests_list[0]} | Helping businesses grow through strategic {interests_list[1] if len(interests_list) > 1 else 'solutions'} | Mentor and industry thought leader"
        ],
        "TikTok": [
            f"{name} ✨\n{profession} by day, content creator by night\n{interests_list[0]} tips & tricks 📚\nFollow for daily motivation! 🔥",
            f"Hey! I'm {name} 👋\n🎯 {profession}\n💡 Sharing {interests_list[0]} hacks\n🌟 Join the journey!",
            f"{profession} sharing real talk about {interests_list[0]} 💯\nDaily content • Tips • Behind the scenes\nLet's grow together! 🚀"
        ]
    }

    templates = bio_templates.get(platform, bio_templates["Instagram"])
    return random.choice(templates)


def format_social_text(text, format_options):
    """Format text with various social media styling options"""
    formatted_text = text

    if "Bold" in format_options:
        # Unicode bold characters (works on most platforms)
        bold_map = {
            'a': '𝗮', 'b': '𝗯', 'c': '𝗰', 'd': '𝗱', 'e': '𝗲', 'f': '𝗳', 'g': '𝗴', 'h': '𝗵', 'i': '𝗶', 'j': '𝗷',
            'k': '𝗸', 'l': '𝗹', 'm': '𝗺', 'n': '𝗻', 'o': '𝗼', 'p': '𝗽', 'q': '𝗾', 'r': '𝗿', 's': '𝘀', 't': '𝘁',
            'u': '𝘂', 'v': '𝘃', 'w': '𝘄', 'x': '𝘅', 'y': '𝘆', 'z': '𝘇',
            'A': '𝗔', 'B': '𝗕', 'C': '𝗖', 'D': '𝗗', 'E': '𝗘', 'F': '𝗙', 'G': '𝗚', 'H': '𝗛', 'I': '𝗜', 'J': '𝗝',
            'K': '𝗞', 'L': '𝗟', 'M': '𝗠', 'N': '𝗡', 'O': '𝗢', 'P': '𝗣', 'Q': '𝗤', 'R': '𝗥', 'S': '𝗦', 'T': '𝗧',
            'U': '𝗨', 'V': '𝗩', 'W': '𝗪', 'X': '𝗫', 'Y': '𝗬', 'Z': '𝗭'
        }
        formatted_text = ''.join(bold_map.get(char, char) for char in formatted_text)

    if "Italic" in format_options:
        # Unicode italic characters
        italic_map = {
            'a': '𝘢', 'b': '𝘣', 'c': '𝘤', 'd': '𝘥', 'e': '𝘦', 'f': '𝘧', 'g': '𝘨', 'h': '𝘩', 'i': '𝘪', 'j': '𝘫',
            'k': '𝘬', 'l': '𝘭', 'm': '𝘮', 'n': '𝘯', 'o': '𝘰', 'p': '𝘱', 'q': '𝘲', 'r': '𝘳', 's': '𝘴', 't': '𝘵',
            'u': '𝘶', 'v': '𝘷', 'w': '𝘸', 'x': '𝘹', 'y': '𝘺', 'z': '𝘻',
            'A': '𝘈', 'B': '𝘉', 'C': '𝘊', 'D': '𝘋', 'E': '𝘌', 'F': '𝘍', 'G': '𝘎', 'H': '𝘏', 'I': '𝘐', 'J': '𝘑',
            'K': '𝘒', 'L': '𝘓', 'M': '𝘔', 'N': '𝘕', 'O': '𝘖', 'P': '𝘗', 'Q': '𝘘', 'R': '𝘙', 'S': '𝘚', 'T': '𝘛',
            'U': '𝘜', 'V': '𝘝', 'W': '𝘞', 'X': '𝘟', 'Y': '𝘠', 'Z': '𝘡'
        }
        formatted_text = ''.join(italic_map.get(char, char) for char in formatted_text)

    if "Strikethrough" in format_options:
        formatted_text = ''.join(char + '\u0336' for char in formatted_text)

    if "Underline" in format_options:
        formatted_text = ''.join(char + '\u0332' for char in formatted_text)

    if "Small Caps" in format_options:
        formatted_text = formatted_text.upper()

    if "Reverse Text" in format_options:
        formatted_text = formatted_text[::-1]

    return formatted_text


def generate_inspirational_quote(category):
    """Generate inspirational quotes by category"""

    quote_database = {
        "Success": [
            ("Success is not final, failure is not fatal: it is the courage to continue that counts.",
             "Winston Churchill"),
            ("The way to get started is to quit talking and begin doing.", "Walt Disney"),
            ("Innovation distinguishes between a leader and a follower.", "Steve Jobs"),
            ("The only impossible journey is the one you never begin.", "Tony Robbins")
        ],
        "Motivation": [
            ("The only way to do great work is to love what you do.", "Steve Jobs"),
            ("Life is what happens to you while you're busy making other plans.", "John Lennon"),
            ("The future belongs to those who believe in the beauty of their dreams.", "Eleanor Roosevelt"),
            ("It is during our darkest moments that we must focus to see the light.", "Aristotle")
        ],
        "Life": [
            ("In the end, we will remember not the words of our enemies, but the silence of our friends.",
             "Martin Luther King Jr."),
            ("Be yourself; everyone else is already taken.", "Oscar Wilde"),
            ("Life is really simple, but we insist on making it complicated.", "Confucius"),
            ("The purpose of our lives is to be happy.", "Dalai Lama")
        ],
        "Business": [
            ("Your most unhappy customers are your greatest source of learning.", "Bill Gates"),
            ("The best time to plant a tree was 20 years ago. The second best time is now.", "Chinese Proverb"),
            ("A business that makes nothing but money is a poor business.", "Henry Ford"),
            ("The way to get started is to quit talking and begin doing.", "Walt Disney")
        ],
        "Love": [
            ("Being deeply loved by someone gives you strength, while loving someone deeply gives you courage.",
             "Lao Tzu"),
            ("The best thing to hold onto in life is each other.", "Audrey Hepburn"),
            ("Love is not about how much you say 'I love you,' but how much you prove that it's true.", "Unknown"),
            ("Where there is love there is life.", "Mahatma Gandhi")
        ],
        "Friendship": [
            ("A friend is someone who knows all about you and still loves you.", "Elbert Hubbard"),
            ("Friendship is the only cement that will ever hold the world together.", "Woodrow Wilson"),
            ("A real friend is one who walks in when the rest of the world walks out.", "Walter Winchell"),
            ("In the cookie of life, friends are the chocolate chips.", "Salman Rushdie")
        ],
        "Wisdom": [
            ("The only true wisdom is in knowing you know nothing.", "Socrates"),
            ("Yesterday is history, tomorrow is a mystery, today is a gift.", "Eleanor Roosevelt"),
            ("It does not matter how slowly you go as long as you do not stop.", "Confucius"),
            ("The journey of a thousand miles begins with one step.", "Lao Tzu")
        ]
    }

    quotes = quote_database.get(category, quote_database["Success"])
    quote, author = random.choice(quotes)
    return quote, author


def find_relevant_emojis(context):
    """Find relevant emojis based on context"""

    emoji_database = {
        "celebration": ["🎉", "🎊", "🥳", "🎈", "🍾", "✨", "🌟", "🔥"],
        "party": ["🎉", "🎊", "🥳", "🍻", "🍾", "🕺", "💃", "🎭", "🎪"],
        "success": ["🏆", "🥇", "👏", "🎯", "💪", "🚀", "⭐", "✅"],
        "business": ["💼", "📈", "💰", "🏢", "📊", "💡", "🎯", "🤝"],
        "love": ["❤️", "💕", "💖", "😍", "💘", "🌹", "💝", "😘"],
        "food": ["🍕", "🍔", "🍰", "🍜", "🥗", "🍳", "😋", "👨‍🍳"],
        "travel": ["✈️", "🌎", "🗺️", "🧳", "📷", "🏝️", "🗼", "🚗"],
        "fitness": ["💪", "🏃‍♀️", "🏋️‍♂️", "🥇", "🔥", "💦", "⚡", "🏆"],
        "nature": ["🌿", "🌱", "🌸", "🌞", "🦋", "🐝", "🌈", "🍃"],
        "technology": ["💻", "📱", "🔧", "⚡", "🤖", "💡", "🚀", "⚙️"]
    }

    # Find matching emojis
    context_lower = context.lower()
    relevant_emojis = []

    for category, emojis in emoji_database.items():
        if category in context_lower or any(word in context_lower for word in category.split()):
            relevant_emojis.extend(emojis)

    # If no specific match, return general positive emojis
    if not relevant_emojis:
        relevant_emojis = ["😊", "👍", "✨", "🌟", "💫", "🎉", "👏", "🔥"]

    return list(set(relevant_emojis))[:8]  # Return unique emojis, max 8


def get_emoji_meaning(emoji):
    """Get meaning/description of emoji"""

    emoji_meanings = {
        "🎉": "Party popper - celebration, achievement",
        "🎊": "Confetti ball - festive occasions",
        "🥳": "Partying face - celebration, fun",
        "🏆": "Trophy - victory, achievement, success",
        "💪": "Flexed biceps - strength, power",
        "🚀": "Rocket - growth, launch, progress",
        "⭐": "Star - excellence, quality",
        "✨": "Sparkles - magic, special, new",
        "🔥": "Fire - hot, trending, amazing",
        "❤️": "Red heart - love, affection",
        "😊": "Smiling face - happiness, friendliness",
        "👍": "Thumbs up - approval, agreement",
        "💡": "Light bulb - ideas, innovation",
        "📈": "Chart increasing - growth, success",
        "🤝": "Handshake - partnership, agreement"
    }

    return emoji_meanings.get(emoji, "Popular emoji for social media")


def generate_content_ideas(content_type, posting_frequency):
    """Generate content calendar ideas"""

    content_templates = {
        "Educational": [
            "Quick tip: Did you know that...",
            "Tutorial Tuesday: How to...",
            "Myth vs Reality: The truth about...",
            "Step-by-step guide to...",
            "Common mistakes to avoid when...",
            "The science behind...",
            "Expert insights on..."
        ],
        "Promotional": [
            "Feature spotlight: Introducing...",
            "Limited time offer: Get...",
            "Customer success story:",
            "Behind the product: How we created...",
            "Special announcement:",
            "Exclusive preview:",
            "Last chance to..."
        ],
        "Behind-the-scenes": [
            "Day in the life of our team",
            "How we make our product",
            "Office culture spotlight",
            "Meet the team member:",
            "Our creative process",
            "Workspace tour",
            "Team building activities"
        ],
        "User-generated": [
            "Customer spotlight:",
            "Share your story using #",
            "Photo contest: Show us your...",
            "Reviews that made our day",
            "Community challenge:",
            "User testimonial:",
            "Fan art feature"
        ],
        "Trending": [
            "Jumping on the latest trend:",
            "Our take on viral topic:",
            "Trend alert: What's hot now",
            "Meme Monday:",
            "Trending hashtag participation",
            "Current events discussion",
            "Pop culture connection"
        ]
    }

    templates = content_templates.get(content_type, content_templates["Educational"])

    # Generate ideas based on frequency
    frequency_map = {
        "Daily": 7,
        "3x/week": 3,
        "Weekly": 1,
        "Bi-weekly": 1
    }

    num_ideas = frequency_map.get(posting_frequency, 7)

    # Select random templates and add context
    ideas = []
    selected_templates = random.sample(templates, min(len(templates), num_ideas))

    for template in selected_templates:
        if content_type == "Educational":
            topics = ["productivity", "industry insights", "best practices", "tools and resources", "skill development"]
            topic = random.choice(topics)
            ideas.append(template.replace("...", f"{topic}"))
        elif content_type == "Promotional":
            ideas.append(template.replace("...", "your latest product/service"))
        else:
            ideas.append(template)

    return ideas


def analyze_text_readability(text):
    """Analyze text readability and engagement potential"""

    blob = TextBlob(text)

    # Basic metrics
    word_count = len(blob.words)
    sentence_count = len(blob.sentences)
    avg_words_per_sentence = word_count / max(sentence_count, 1)

    # Readability score (simplified Flesch Reading Ease)
    avg_sentence_length = avg_words_per_sentence
    avg_syllables_per_word = sum(count_syllables(str(word)) for word in blob.words) / max(word_count, 1)

    flesch_score = 206.835 - (1.015 * avg_sentence_length) - (84.6 * avg_syllables_per_word)
    flesch_score = max(0, min(100, flesch_score))  # Clamp between 0-100

    # Engagement factors
    has_question = '?' in text
    has_exclamation = '!' in text
    has_emoji = any(ord(char) > 127 for char in text)
    has_hashtags = '#' in text
    has_mentions = '@' in text

    engagement_score = 50  # Base score
    if has_question:
        engagement_score += 10
    if has_exclamation:
        engagement_score += 8
    if has_emoji:
        engagement_score += 12
    if has_hashtags:
        engagement_score += 15
    if has_mentions:
        engagement_score += 5
    if word_count < 50:
        engagement_score += 10  # Shorter posts often perform better

    engagement_score = min(100, engagement_score)

    return {
        'readability_score': flesch_score,
        'engagement_score': engagement_score,
        'word_count': word_count,
        'sentence_count': sentence_count,
        'avg_words_per_sentence': avg_words_per_sentence,
        'has_question': has_question,
        'has_exclamation': has_exclamation,
        'has_emoji': has_emoji,
        'has_hashtags': has_hashtags
    }


def count_syllables(word):
    """Count syllables in a word (simplified)"""
    word = word.lower()
    vowels = "aeiouy"
    syllable_count = 0
    previous_was_vowel = False

    for char in word:
        is_vowel = char in vowels
        if is_vowel and not previous_was_vowel:
            syllable_count += 1
        previous_was_vowel = is_vowel

    # Adjust for silent e
    if word.endswith('e') and syllable_count > 1:
        syllable_count -= 1

    return max(1, syllable_count)  # Every word has at least 1 syllable


def extract_keywords(text, num_keywords=10):
    """Extract key terms from text"""

    blob = TextBlob(text)

    # Get word frequency
    word_freq = {}
    for word in blob.words:
        word_lower = word.lower()
        if len(word_lower) > 3 and word_lower.isalpha():  # Filter short words and non-alphabetic
            word_freq[word_lower] = word_freq.get(word_lower, 0) + 1

    # Sort by frequency
    keywords = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)

    return [keyword[0] for keyword in keywords[:num_keywords]]


def sentiment_analysis(text):
    """Analyze sentiment of text"""

    blob = TextBlob(text)

    polarity = blob.sentiment.polarity  # -1 to 1
    subjectivity = blob.sentiment.subjectivity  # 0 to 1

    # Determine sentiment category
    if polarity > 0.1:
        sentiment = "positive"
    elif polarity < -0.1:
        sentiment = "negative"
    else:
        sentiment = "neutral"

    confidence = abs(polarity)

    return {
        'sentiment': sentiment,
        'polarity': polarity,
        'subjectivity': subjectivity,
        'confidence': confidence
    }
