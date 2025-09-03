import random
import json
from datetime import datetime
import hashlib
import re
from textblob import TextBlob


def generate_ai_content(content_type, topic, tone, length, target_audience, key_points=""):
    """Generate AI-powered content using templates and patterns"""

    # Content templates based on type and tone
    content_templates = {
        "Social Media Post": {
            "Professional": [
                "Exploring the latest developments in {topic}. Key insights for {target_audience}:",
                "Industry update: {topic} continues to evolve. Here's what {target_audience} need to know:",
                "Breaking down {topic} for {target_audience}. Essential information ahead:"
            ],
            "Casual": [
                "Just discovered something interesting about {topic}! 🤔 Perfect for {target_audience}:",
                "Quick thoughts on {topic} - especially relevant if you're {target_audience}:",
                "Anyone else fascinated by {topic}? Great insights for {target_audience}:"
            ],
            "Humorous": [
                "Me trying to explain {topic} to {target_audience}: *insert confused emoji* 😅",
                "Plot twist: {topic} is actually perfect for {target_audience}! Here's why:",
                "{topic} got me like... but seriously, {target_audience} should know this:"
            ],
            "Inspirational": [
                "{topic} reminds us that every challenge is an opportunity for {target_audience} to grow.",
                "The beauty of {topic} lies in its potential to transform how {target_audience} approach their goals.",
                "Today's lesson from {topic}: {target_audience} should never underestimate their potential."
            ],
            "Educational": [
                "Let's dive deep into {topic}. A comprehensive guide for {target_audience}:",
                "Understanding {topic}: Essential knowledge every {target_audience} should have:",
                "Mastering {topic}: Step-by-step insights for {target_audience}:"
            ]
        },
        "Blog Article": {
            "Professional": [
                "In today's rapidly evolving landscape, {topic} has become increasingly important for {target_audience}. This comprehensive analysis explores the key factors, challenges, and opportunities that define this space.",
                "The significance of {topic} in modern business cannot be overstated, particularly for {target_audience}. This article examines current trends, best practices, and strategic implications.",
                "As {target_audience} continue to navigate an increasingly complex environment, understanding {topic} has become essential for sustained success."
            ],
            "Educational": [
                "Welcome to our comprehensive guide on {topic}, specifically designed for {target_audience}. Throughout this article, we'll explore fundamental concepts, practical applications, and actionable strategies.",
                "Learning about {topic} doesn't have to be complicated. This beginner-friendly guide helps {target_audience} understand the essentials through clear explanations and practical examples.",
                "Whether you're new to {topic} or looking to deepen your understanding, this guide provides {target_audience} with the knowledge and tools needed for success."
            ]
        },
        "Product Description": {
            "Professional": [
                "Introducing our latest innovation in {topic}, specifically engineered for {target_audience}. This premium solution delivers unparalleled performance and reliability.",
                "Designed with {target_audience} in mind, our {topic} solution represents the perfect blend of functionality, quality, and value.",
                "Experience the next generation of {topic} technology, crafted to meet the unique needs of {target_audience}."
            ],
            "Casual": [
                "Hey {target_audience}! Looking for an awesome {topic} solution? You've found it! 🎉",
                "Perfect for {target_audience} who want {topic} without the hassle. Simple, effective, amazing!",
                "Finally, a {topic} product that actually gets what {target_audience} need. Game-changer alert! 🚀"
            ]
        }
    }

    # Select appropriate template
    type_templates = content_templates.get(content_type, content_templates["Social Media Post"])
    tone_templates = type_templates.get(tone, type_templates.get("Professional", [
        "Generic content about {topic} for {target_audience}."]))

    # Choose random template
    base_template = random.choice(tone_templates)

    # Fill in the template
    content = base_template.format(topic=topic, target_audience=target_audience)

    # Extend content based on length
    if length == "Medium (100-300 words)":
        extensions = generate_content_extensions(topic, target_audience, key_points, "medium")
        content += " " + " ".join(extensions[:2])
    elif length == "Long (300+ words)":
        extensions = generate_content_extensions(topic, target_audience, key_points, "long")
        content += " " + " ".join(extensions)

    # Add key points if provided
    if key_points:
        key_points_list = [point.strip() for point in key_points.split(",") if point.strip()]
        if key_points_list:
            content += f" Key areas to consider: {', '.join(key_points_list)}."

    # Add appropriate call-to-action based on content type
    cta = generate_call_to_action(content_type, tone)
    content += " " + cta

    return content


def generate_content_extensions(topic, target_audience, key_points, length_type):
    """Generate content extensions for longer pieces"""

    extensions = [
        f"The impact of {topic} on {target_audience} has been significant, with measurable improvements in efficiency and outcomes.",
        f"Recent studies show that {target_audience} who embrace {topic} see substantial benefits in their daily operations.",
        f"Understanding the nuances of {topic} allows {target_audience} to make more informed decisions and achieve better results.",
        f"The evolving landscape of {topic} presents both challenges and opportunities for forward-thinking {target_audience}.",
        f"Best practices in {topic} continue to emerge, helping {target_audience} optimize their approach and maximize value.",
        f"Industry leaders consistently emphasize the importance of {topic} for {target_audience} looking to stay competitive.",
        f"Successful implementation of {topic} strategies requires {target_audience} to consider multiple factors and potential outcomes."
    ]

    if length_type == "medium":
        return extensions[:3]
    else:  # long
        return extensions[:5]


def generate_call_to_action(content_type, tone):
    """Generate appropriate call-to-action"""

    ctas = {
        "Social Media Post": {
            "Professional": "Share your thoughts in the comments below.",
            "Casual": "What do you think? Drop a comment! 💬",
            "Humorous": "Anyone else relate to this? Let me know in the comments! 😄",
            "Inspirational": "What's your experience with this? Share your story below! ✨",
            "Educational": "Found this helpful? Save this post and share with others who might benefit!"
        },
        "Blog Article": {
            "Professional": "We'd love to hear your perspective on this topic. Please share your insights in the comments section.",
            "Educational": "Ready to put this knowledge into practice? Start implementing these strategies today.",
            "Casual": "Got questions or want to share your experience? We're here to help!"
        },
        "Product Description": {
            "Professional": "Contact our team today to learn how this solution can benefit your organization.",
            "Casual": "Ready to try it out? Get yours today and see the difference! 🛒"
        }
    }

    type_ctas = ctas.get(content_type, ctas["Social Media Post"])
    return type_ctas.get(tone, "Thank you for reading!")


def analyze_content_quality(content):
    """Analyze content quality across multiple dimensions"""

    # Basic text analysis
    word_count = len(content.split())
    sentence_count = len([s for s in content.split('.') if s.strip()])

    # Readability score (simplified)
    avg_words_per_sentence = word_count / max(sentence_count, 1)
    readability_score = min(10, max(1, 11 - (avg_words_per_sentence / 10)))

    # Engagement factors
    engagement_score = 5  # Base score

    # Check for engagement elements
    if '?' in content:
        engagement_score += 1.5  # Questions increase engagement
    if '!' in content:
        engagement_score += 1  # Exclamations show enthusiasm
    if any(emoji_char in content for emoji_char in ['😊', '🎉', '💬', '✨', '🚀', '💡']):
        engagement_score += 1  # Emojis increase engagement
    if len([w for w in content.lower().split() if w in ['you', 'your', 'we', 'our']]) > 0:
        engagement_score += 1  # Personal pronouns increase connection

    # Power words check
    power_words = ['amazing', 'incredible', 'essential', 'proven', 'ultimate', 'exclusive', 'guaranteed', 'powerful',
                   'effective', 'revolutionary']
    power_word_count = sum(1 for word in power_words if word.lower() in content.lower())
    if power_word_count > 0:
        engagement_score += min(2, power_word_count * 0.5)

    engagement_score = min(10, engagement_score)

    # SEO factors
    seo_score = 5  # Base score

    # Keyword density (simplified)
    words = content.lower().split()
    word_freq = {}
    for word in words:
        if len(word) > 3:  # Only count words longer than 3 characters
            word_freq[word] = word_freq.get(word, 0) + 1

    # Check for repeated keywords (good for SEO)
    max_freq = max(word_freq.values()) if word_freq else 0
    if max_freq > 2:
        seo_score += 1
    if max_freq > 4:
        seo_score += 1

    # Length factor for SEO
    if 150 <= word_count <= 300:
        seo_score += 2  # Optimal length for social media
    elif 300 <= word_count <= 600:
        seo_score += 1.5  # Good for blog posts

    seo_score = min(10, seo_score)

    return {
        "readability": readability_score,
        "engagement_score": engagement_score,
        "seo_score": seo_score,
        "word_count": word_count,
        "sentence_count": sentence_count,
        "avg_words_per_sentence": round(avg_words_per_sentence, 1),
        "power_words_used": power_word_count,
        "recommendations": generate_content_recommendations(readability_score, engagement_score, seo_score)
    }


def generate_content_recommendations(readability, engagement, seo):
    """Generate improvement recommendations based on analysis"""

    recommendations = []

    if readability < 6:
        recommendations.append("Simplify sentence structure and use shorter sentences")
        recommendations.append("Replace complex words with simpler alternatives")

    if engagement < 6:
        recommendations.append("Add more questions to encourage interaction")
        recommendations.append("Include relevant emojis to increase visual appeal")
        recommendations.append("Use more personal pronouns (you, your, we, our)")

    if seo < 6:
        recommendations.append("Optimize keyword usage and density")
        recommendations.append("Consider adjusting content length for better SEO")
        recommendations.append("Include more relevant topic-specific terms")

    return recommendations


def generate_ai_image_placeholder(prompt, style, dimensions, color_preference):
    """Generate AI image specifications (placeholder for actual AI image generation)"""

    # Style parameters
    style_parameters = {
        "Photorealistic": {"realism": 0.95, "detail": "high", "lighting": "natural"},
        "Digital Art": {"realism": 0.7, "detail": "high", "lighting": "dramatic"},
        "Illustration": {"realism": 0.5, "detail": "medium", "lighting": "stylized"},
        "Cartoon": {"realism": 0.3, "detail": "medium", "lighting": "bright"},
        "Abstract": {"realism": 0.1, "detail": "low", "lighting": "artistic"},
        "Minimalist": {"realism": 0.6, "detail": "low", "lighting": "clean"}
    }

    # Dimension mappings
    dimension_map = {
        "Square (1:1)": {"width": 1024, "height": 1024, "aspect_ratio": "1:1"},
        "Portrait (4:5)": {"width": 1024, "height": 1280, "aspect_ratio": "4:5"},
        "Landscape (16:9)": {"width": 1920, "height": 1080, "aspect_ratio": "16:9"},
        "Story (9:16)": {"width": 1080, "height": 1920, "aspect_ratio": "9:16"}
    }

    # Color scheme parameters
    color_parameters = {
        "Vibrant": {"saturation": 0.9, "brightness": 0.8, "contrast": 0.8},
        "Muted": {"saturation": 0.5, "brightness": 0.6, "contrast": 0.6},
        "Monochrome": {"saturation": 0.1, "brightness": 0.7, "contrast": 0.9},
        "Warm Tones": {"temperature": "warm", "saturation": 0.7, "brightness": 0.7},
        "Cool Tones": {"temperature": "cool", "saturation": 0.7, "brightness": 0.7}
    }

    # Generate unique generation ID
    generation_id = hashlib.md5(f"{prompt}{style}{dimensions}".encode()).hexdigest()[:12]

    return {
        "generation_id": generation_id,
        "prompt": prompt,
        "style": style,
        "style_parameters": style_parameters.get(style, style_parameters["Photorealistic"]),
        "dimensions": dimension_map.get(dimensions, dimension_map["Square (1:1)"]),
        "color_parameters": color_parameters.get(color_preference, color_parameters["Vibrant"]),
        "estimated_generation_time": "30-60 seconds",
        "model_suggested": "DALL-E 3" if style == "Photorealistic" else "Midjourney" if style in ["Digital Art",
                                                                                                  "Artistic"] else "Stable Diffusion",
        "quality_settings": {
            "resolution": "high",
            "seed": random.randint(1000000, 9999999),
            "iterations": 50,
            "guidance_scale": 7.5
        },
        "api_endpoint": f"/api/generate-image/{generation_id}",
        "status": "queued"
    }


def build_ai_chatbot(name, personality, faq_data, response_style):
    """Build AI chatbot configuration"""

    # Parse FAQ data
    faq_pairs = []
    for line in faq_data.strip().split('\n'):
        if ':' in line:
            question, answer = line.split(':', 1)
            faq_pairs.append({
                "question": question.strip(),
                "answer": answer.strip(),
                "keywords": extract_keywords_from_text(question.strip())
            })

    # Personality configurations
    personality_configs = {
        "Friendly": {
            "greeting": "Hi there! 😊 How can I help you today?",
            "tone_modifiers": ["friendly", "warm", "approachable"],
            "response_prefixes": ["I'd be happy to help!", "Great question!", "Thanks for asking!"],
            "fallback_responses": ["I'm not sure about that, but I'd love to help you find the answer!",
                                   "That's a great question! Let me connect you with someone who can help."]
        },
        "Professional": {
            "greeting": "Hello! Welcome to our support system. How may I assist you?",
            "tone_modifiers": ["professional", "courteous", "efficient"],
            "response_prefixes": ["Certainly,", "Of course,", "I can help with that."],
            "fallback_responses": [
                "I don't have that specific information available. Please contact our support team for detailed assistance.",
                "For that particular inquiry, I recommend speaking with our specialized support team."]
        },
        "Helpful": {
            "greeting": "Welcome! I'm here to help you with any questions you might have! 🤝",
            "tone_modifiers": ["helpful", "supportive", "encouraging"],
            "response_prefixes": ["I'm here to help!", "Let me assist you with that!", "I'd be glad to help!"],
            "fallback_responses": [
                "I want to make sure I give you the right information. Let me connect you with an expert!",
                "I'm always here to help! For that specific question, our team can provide better assistance."]
        },
        "Casual": {
            "greeting": "Hey! What's up? How can I help you out today? 👋",
            "tone_modifiers": ["casual", "relaxed", "conversational"],
            "response_prefixes": ["Sure thing!", "No problem!", "Absolutely!"],
            "fallback_responses": ["Hmm, I'm not totally sure about that one. Want me to get someone else to help?",
                                   "That's a good one! Let me grab someone who knows more about that."]
        },
        "Formal": {
            "greeting": "Good day. I am your virtual assistant. How may I be of service?",
            "tone_modifiers": ["formal", "respectful", "structured"],
            "response_prefixes": ["I shall assist you with", "Allow me to help", "I am pleased to inform you"],
            "fallback_responses": [
                "I regret that I do not have that information readily available. Please consult our support team.",
                "For that specific inquiry, I recommend contacting our customer service department."]
        }
    }

    config = personality_configs.get(personality, personality_configs["Friendly"])

    # Response style configurations
    style_configs = {
        "Concise": {"max_length": 50, "detail_level": "minimal"},
        "Detailed": {"max_length": 200, "detail_level": "comprehensive"},
        "Conversational": {"max_length": 100, "detail_level": "moderate"},
        "Step-by-step": {"max_length": 150, "detail_level": "instructional"}
    }

    style_config = style_configs.get(response_style, style_configs["Conversational"])

    return {
        "chatbot_name": name,
        "personality": personality,
        "personality_config": config,
        "response_style": response_style,
        "style_config": style_config,
        "knowledge_base": faq_pairs,
        "total_knowledge_items": len(faq_pairs),
        "training_status": "ready",
        "capabilities": [
            "FAQ responses",
            "Keyword matching",
            "Sentiment analysis",
            "Escalation handling",
            "Multi-language support (basic)"
        ],
        "integration_endpoints": {
            "webhook_url": f"/api/chatbot/{name.lower()}/webhook",
            "api_key": f"chatbot_{hashlib.md5(name.encode()).hexdigest()[:16]}",
            "supported_platforms": ["Web widget", "Facebook Messenger", "WhatsApp", "Telegram"]
        }
    }


def extract_keywords_from_text(text):
    """Extract keywords from text for chatbot matching"""

    # Remove common stop words
    stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are',
                  'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
                  'should', 'could', 'can', 'may', 'might', 'must'}

    # Extract words, convert to lowercase, remove punctuation
    words = re.findall(r'\b\w+\b', text.lower())
    keywords = [word for word in words if word not in stop_words and len(word) > 2]

    return keywords


def simulate_chatbot_response(question, chatbot_config):
    """Simulate chatbot response based on configuration"""

    question_keywords = extract_keywords_from_text(question)

    # Try to match with knowledge base
    best_match = None
    best_score = 0

    for faq_item in chatbot_config["knowledge_base"]:
        # Calculate keyword match score
        common_keywords = set(question_keywords) & set(faq_item["keywords"])
        score = len(common_keywords) / max(len(question_keywords), 1)

        if score > best_score and score > 0.3:  # Minimum threshold
            best_match = faq_item
            best_score = score

    personality_config = chatbot_config["personality_config"]

    if best_match:
        # Found a match, return the answer with personality
        prefix = random.choice(personality_config["response_prefixes"])
        response = f"{prefix} {best_match['answer']}"

        # Add personality touch
        if chatbot_config["personality"] == "Friendly":
            response += " Is there anything else I can help you with? 😊"
        elif chatbot_config["personality"] == "Professional":
            response += " Please let me know if you need any additional assistance."

        return response
    else:
        # No match found, use fallback
        return random.choice(personality_config["fallback_responses"])


def analyze_text_sentiment(text, analysis_type):
    """Analyze text sentiment with different analysis types"""

    blob = TextBlob(text)
    polarity = blob.sentiment.polarity  # -1 to 1
    subjectivity = blob.sentiment.subjectivity  # 0 to 1

    if analysis_type == "Basic Sentiment":
        # Determine sentiment category
        if polarity > 0.1:
            sentiment = "positive"
        elif polarity < -0.1:
            sentiment = "negative"
        else:
            sentiment = "neutral"

        confidence = abs(polarity)

        recommendations = []
        if sentiment == "negative" and confidence > 0.5:
            recommendations.append("Consider addressing negative sentiment in responses")
            recommendations.append("Monitor for customer service opportunities")
        elif sentiment == "positive":
            recommendations.append("Leverage positive sentiment for testimonials or shares")
            recommendations.append("Engage with positive feedback to build relationships")
        else:
            recommendations.append("Neutral content may benefit from more emotional language")

        return {
            "sentiment": sentiment,
            "confidence": confidence,
            "polarity": polarity,
            "subjectivity": subjectivity,
            "recommendations": recommendations
        }

    elif analysis_type == "Emotion Detection":
        # Simulate emotion detection based on keywords
        emotions = {
            "joy": 0,
            "anger": 0,
            "fear": 0,
            "sadness": 0,
            "surprise": 0,
            "disgust": 0
        }

        # Simple keyword-based emotion detection
        text_lower = text.lower()

        joy_words = ['happy', 'excited', 'love', 'amazing', 'wonderful', 'great', 'awesome', 'fantastic']
        anger_words = ['angry', 'frustrated', 'hate', 'terrible', 'awful', 'worst', 'horrible']
        fear_words = ['scared', 'worried', 'concerned', 'afraid', 'nervous', 'anxious']
        sadness_words = ['sad', 'disappointed', 'upset', 'depressed', 'unhappy']
        surprise_words = ['surprised', 'unexpected', 'wow', 'amazing', 'incredible']

        for word in joy_words:
            if word in text_lower:
                emotions["joy"] += 0.3

        for word in anger_words:
            if word in text_lower:
                emotions["anger"] += 0.4

        for word in fear_words:
            if word in text_lower:
                emotions["fear"] += 0.3

        for word in sadness_words:
            if word in text_lower:
                emotions["sadness"] += 0.3

        for word in surprise_words:
            if word in text_lower:
                emotions["surprise"] += 0.2

        # Normalize emotions
        total_emotion = sum(emotions.values())
        if total_emotion > 0:
            for emotion in emotions:
                emotions[emotion] = emotions[emotion] / total_emotion
        else:
            # Default neutral distribution
            emotions = {emotion: 0.16 for emotion in emotions}

        recommendations = []
        dominant_emotion = max(emotions.items(), key=lambda x: x[1])

        if dominant_emotion[0] == "joy":
            recommendations.append("Amplify positive emotions in marketing materials")
        elif dominant_emotion[0] == "anger":
            recommendations.append("Address concerns and provide solutions")
        elif dominant_emotion[0] == "fear":
            recommendations.append("Provide reassurance and build trust")

        return {
            "emotions": emotions,
            "dominant_emotion": dominant_emotion[0],
            "confidence": dominant_emotion[1],
            "recommendations": recommendations
        }

    elif analysis_type == "Intent Analysis":
        # Analyze user intent
        text_lower = text.lower()

        intent_keywords = {
            "question": ['what', 'how', 'when', 'where', 'why', 'who', '?'],
            "complaint": ['bad', 'terrible', 'awful', 'problem', 'issue', 'wrong', 'not working'],
            "compliment": ['great', 'love', 'amazing', 'awesome', 'fantastic', 'excellent'],
            "request": ['please', 'can you', 'could you', 'would you', 'need', 'want'],
            "information": ['tell me', 'show me', 'explain', 'describe', 'information about']
        }

        intent_scores = {}

        for intent, keywords in intent_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            intent_scores[intent] = score / len(keywords)

        # Determine primary intent
        primary_intent = max(intent_scores.items(), key=lambda x: x[1])

        recommendations = []
        if primary_intent[0] == "question":
            recommendations.append("Provide clear, informative answers")
            recommendations.append("Consider creating FAQ content")
        elif primary_intent[0] == "complaint":
            recommendations.append("Respond promptly with solutions")
            recommendations.append("Escalate to customer service if needed")
        elif primary_intent[0] == "compliment":
            recommendations.append("Thank the user and build on positive feedback")
            recommendations.append("Encourage sharing or reviews")

        return {
            "primary_intent": primary_intent[0],
            "intent_confidence": primary_intent[1],
            "all_intents": intent_scores,
            "recommendations": recommendations
        }


def generate_ai_hashtags(post_content, platform, strategy, max_hashtags):
    """Generate smart hashtags using AI-like analysis"""

    # Extract keywords from post content
    content_keywords = extract_keywords_from_text(post_content)

    # Platform-specific hashtag patterns
    platform_patterns = {
        "Instagram": {
            "popular_prefixes": ["insta", "ig", "photo", "pic"],
            "trending_suffixes": ["daily", "life", "love", "style", "inspo"],
            "max_recommended": 30
        },
        "Twitter": {
            "popular_prefixes": ["twitter", "tweet"],
            "trending_suffixes": ["news", "update", "alert", "chat"],
            "max_recommended": 5
        },
        "LinkedIn": {
            "popular_prefixes": ["linkedin", "professional", "career"],
            "trending_suffixes": ["tips", "advice", "network", "growth"],
            "max_recommended": 10
        },
        "TikTok": {
            "popular_prefixes": ["tiktok", "viral", "trending"],
            "trending_suffixes": ["challenge", "trend", "fyp", "viral"],
            "max_recommended": 20
        }
    }

    platform_config = platform_patterns.get(platform, platform_patterns["Instagram"])

    # Strategy-based hashtag generation
    generated_hashtags = []

    if strategy == "High Reach":
        # Focus on popular, high-volume hashtags
        popular_bases = ["love", "life", "happy", "beautiful", "amazing", "good", "best", "new", "follow", "like"]
        for base in popular_bases[:5]:
            generated_hashtags.append(f"#{base}")

        # Add platform-specific popular hashtags
        for prefix in platform_config["popular_prefixes"][:2]:
            generated_hashtags.append(f"#{prefix}")

    elif strategy == "Niche Targeting":
        # Use content keywords for niche targeting
        for keyword in content_keywords[:8]:
            generated_hashtags.append(f"#{keyword}")
            # Add variations
            if len(keyword) > 4:
                generated_hashtags.append(f"#{keyword}tips")
                generated_hashtags.append(f"#{keyword}life")

    elif strategy == "Trending":
        # Add trending hashtags (simulated)
        trending_hashtags = ["#trending", "#viral", "#2025trends", "#newtrend", "#popular", "#hot"]
        generated_hashtags.extend(trending_hashtags[:6])

        # Add platform trending suffixes
        for suffix in platform_config["trending_suffixes"][:3]:
            generated_hashtags.append(f"#{suffix}")

    elif strategy == "Branded":
        # Create branded hashtags
        if content_keywords:
            brand_base = content_keywords[0]
            generated_hashtags.extend([
                f"#{brand_base}brand",
                f"#{brand_base}community",
                f"#{brand_base}family",
                f"#{brand_base}official"
            ])

    else:  # Mixed strategy
        # Combine different approaches
        generated_hashtags.extend([f"#{kw}" for kw in content_keywords[:4]])
        generated_hashtags.extend(["#love", "#life", "#trending", "#follow"])
        generated_hashtags.extend([f"#{platform_config['popular_prefixes'][0]}"])

    # Remove duplicates and limit to max_hashtags
    unique_hashtags = list(set(generated_hashtags))
    limited_hashtags = unique_hashtags[:min(max_hashtags, platform_config["max_recommended"])]

    # Categorize hashtags for breakdown
    breakdown = {
        "Content-Specific": [tag for tag in limited_hashtags if any(kw in tag.lower() for kw in content_keywords)],
        "Popular/Trending": [tag for tag in limited_hashtags if
                             any(pop in tag.lower() for pop in ["love", "life", "trending", "viral", "popular"])],
        "Platform-Specific": [tag for tag in limited_hashtags if
                              any(prefix in tag.lower() for prefix in platform_config["popular_prefixes"])],
        "Community": [tag for tag in limited_hashtags if
                      any(comm in tag.lower() for comm in ["community", "family", "tips", "daily"])]
    }

    # Clean up empty categories
    breakdown = {k: v for k, v in breakdown.items() if v}

    return {
        "hashtags": limited_hashtags,
        "total_count": len(limited_hashtags),
        "platform": platform,
        "strategy": strategy,
        "breakdown": breakdown,
        "performance_estimate": estimate_hashtag_performance(limited_hashtags, platform, strategy)
    }


def estimate_hashtag_performance(hashtags, platform, strategy):
    """Estimate hashtag performance metrics"""

    # Simple performance estimation based on strategy and platform
    base_reach = {
        "Instagram": 5000,
        "Twitter": 2000,
        "LinkedIn": 1500,
        "TikTok": 8000
    }

    platform_reach = base_reach.get(platform, 3000)

    strategy_multipliers = {
        "High Reach": 1.8,
        "Niche Targeting": 0.7,
        "Trending": 2.2,
        "Branded": 0.5,
        "Mixed": 1.2
    }

    multiplier = strategy_multipliers.get(strategy, 1.0)
    estimated_reach = int(platform_reach * multiplier * (0.8 + random.random() * 0.4))

    return {
        "estimated_reach": estimated_reach,
        "engagement_potential": "High" if multiplier > 1.5 else "Medium" if multiplier > 1.0 else "Low",
        "competition_level": "High" if strategy == "High Reach" else "Medium" if strategy == "Mixed" else "Low",
        "recommendation": get_hashtag_strategy_recommendation(strategy, platform)
    }


def get_hashtag_strategy_recommendation(strategy, platform):
    """Get recommendation for hashtag strategy"""

    recommendations = {
        "High Reach": f"Great for maximum visibility on {platform}. Monitor performance and adjust based on engagement.",
        "Niche Targeting": f"Perfect for building engaged community on {platform}. Focus on quality interactions.",
        "Trending": f"Excellent for viral potential on {platform}. Act quickly while trends are hot.",
        "Branded": f"Ideal for brand building on {platform}. Encourage user-generated content with these hashtags.",
        "Mixed": f"Balanced approach for {platform}. Test different combinations to find what works best."
    }

    return recommendations.get(strategy, "Monitor performance and adjust strategy based on results.")


def predict_post_performance(content, post_time, post_day, has_media, media_type):
    """Predict post performance using AI-like analysis"""

    # Analyze content factors
    content_score = 50  # Base score

    # Content quality factors
    word_count = len(content.split())
    if 50 <= word_count <= 150:
        content_score += 15  # Optimal length
    elif word_count < 30:
        content_score -= 10  # Too short
    elif word_count > 200:
        content_score -= 5  # Too long

    # Engagement factors
    if '?' in content:
        content_score += 10  # Questions encourage engagement
    if '!' in content:
        content_score += 5  # Excitement
    if '#' in content:
        content_score += 8  # Hashtags increase discoverability
    if '@' in content:
        content_score += 5  # Mentions increase reach

    # Timing factors
    timing_score = 50

    # Day of week impact
    day_multipliers = {
        "Monday": 0.9, "Tuesday": 1.1, "Wednesday": 1.0, "Thursday": 1.1,
        "Friday": 1.2, "Saturday": 1.0, "Sunday": 0.8
    }
    timing_score *= day_multipliers.get(post_day, 1.0)

    # Time of day impact (simplified)
    hour = post_time.hour
    if 9 <= hour <= 11:  # Morning peak
        timing_score *= 1.3
    elif 12 <= hour <= 14:  # Lunch peak
        timing_score *= 1.1
    elif 17 <= hour <= 19:  # Evening peak
        timing_score *= 1.4
    elif 20 <= hour <= 22:  # Night peak
        timing_score *= 1.2
    else:
        timing_score *= 0.8  # Off-peak

    # Media factors
    media_score = 50
    if has_media:
        media_multipliers = {
            "Image": 1.5,
            "Video": 2.2,
            "Carousel": 1.8,
            "Story": 1.3
        }
        media_score *= media_multipliers.get(media_type, 1.5)
    else:
        media_score *= 0.7  # Text-only posts perform lower

    # Calculate overall performance score
    overall_score = (content_score + timing_score + media_score) / 3

    # Convert to predicted metrics
    base_likes = int(overall_score * 10 * (0.8 + random.random() * 0.4))
    base_comments = int(base_likes * 0.05 * (0.7 + random.random() * 0.6))
    base_shares = int(base_likes * 0.02 * (0.5 + random.random() * 1.0))

    engagement_rate = ((base_likes + base_comments + base_shares) / (base_likes * 10)) * 100

    # Performance factors analysis
    positive_factors = []
    negative_factors = []

    if content_score > 60:
        positive_factors.append("Well-optimized content length and engagement elements")
    elif content_score < 45:
        negative_factors.append("Content could be more engaging")

    if timing_score > 60:
        positive_factors.append("Optimal posting time and day")
    elif timing_score < 45:
        negative_factors.append("Posting time may not be optimal for audience")

    if has_media and media_type in ["Video", "Carousel"]:
        positive_factors.append(f"{media_type} content typically performs well")
    elif not has_media:
        negative_factors.append("Adding visual content could improve performance")

    # Optimization suggestions
    suggestions = []

    if engagement_rate < 3:
        suggestions.append("Add more call-to-action elements")
        suggestions.append("Include relevant hashtags and mentions")

    if not has_media:
        suggestions.append("Consider adding an image or video")

    if content_score < 50:
        suggestions.append("Optimize content length (50-150 words)")
        suggestions.append("Add questions or exclamations for engagement")

    if timing_score < 50:
        suggestions.append("Consider posting during peak engagement hours (9-11 AM, 5-7 PM)")

    return {
        "likes": base_likes,
        "comments": base_comments,
        "shares": base_shares,
        "engagement_rate": round(engagement_rate, 1),
        "overall_score": round(overall_score, 1),
        "factors": {
            "positive": positive_factors,
            "negative": negative_factors
        },
        "suggestions": suggestions,
        "confidence_level": "Medium" if 40 <= overall_score <= 70 else "High" if overall_score > 70 else "Low"
    }


def optimize_content_with_ai(original_content, optimization_goal, platform):
    """Optimize content using AI-like techniques"""

    optimization_strategies = {
        "Increase Engagement": {
            "techniques": [
                "Add compelling questions",
                "Include call-to-action phrases",
                "Use power words",
                "Add relevant emojis",
                "Create urgency or curiosity"
            ]
        },
        "Improve Readability": {
            "techniques": [
                "Shorten complex sentences",
                "Replace difficult words",
                "Improve flow and structure",
                "Add bullet points or lists",
                "Use active voice"
            ]
        },
        "Boost SEO": {
            "techniques": [
                "Optimize keyword density",
                "Add relevant hashtags",
                "Include location keywords",
                "Improve meta descriptions",
                "Use semantic keywords"
            ]
        },
        "Enhance CTR": {
            "techniques": [
                "Create compelling headlines",
                "Add curiosity gaps",
                "Include benefit-focused language",
                "Use numbers and statistics",
                "Create sense of urgency"
            ]
        },
        "Better Accessibility": {
            "techniques": [
                "Simplify language",
                "Add alt text descriptions",
                "Improve contrast in text",
                "Use clear, simple sentences",
                "Avoid complex jargon"
            ]
        }
    }

    strategy = optimization_strategies.get(optimization_goal, optimization_strategies["Increase Engagement"])

    # Apply optimizations based on goal
    optimized_content = original_content
    improvements_made = []

    if optimization_goal == "Increase Engagement":
        # Add engaging elements
        if "?" not in optimized_content:
            optimized_content += " What do you think about this?"
            improvements_made.append("Added engaging question")

        # Add call-to-action if missing
        if "comment" not in optimized_content.lower() and "share" not in optimized_content.lower():
            optimized_content += " Share your thoughts in the comments below!"
            improvements_made.append("Added call-to-action")

        # Add emoji if missing
        if not any(ord(char) > 127 for char in optimized_content):
            optimized_content += " ✨"
            improvements_made.append("Added relevant emoji")

    elif optimization_goal == "Improve Readability":
        # Simplify sentences (basic implementation)
        sentences = optimized_content.split('.')
        simplified_sentences = []

        for sentence in sentences:
            if len(sentence.split()) > 20:  # Long sentence
                # Split long sentences (simplified)
                mid_point = len(sentence) // 2
                space_index = sentence.find(' ', mid_point)
                if space_index != -1:
                    simplified_sentences.extend([sentence[:space_index] + '.', sentence[space_index:]])
                    improvements_made.append("Simplified long sentences")
                else:
                    simplified_sentences.append(sentence)
            else:
                simplified_sentences.append(sentence)

        optimized_content = '.'.join(simplified_sentences)

    elif optimization_goal == "Boost SEO":
        # Add relevant keywords and hashtags
        words = original_content.lower().split()
        if len(words) > 0:
            main_keyword = max(set(words), key=words.count)
            if f"#{main_keyword}" not in optimized_content:
                optimized_content += f" #{main_keyword} #socialmedia"
                improvements_made.append("Added relevant hashtags for SEO")

    elif optimization_goal == "Enhance CTR":
        # Add compelling elements
        power_words = ["amazing", "incredible", "proven", "ultimate", "exclusive", "guaranteed"]
        added_power_words = False

        for word in power_words:
            if word.lower() not in optimized_content.lower():
                optimized_content = word.capitalize() + " " + optimized_content
                improvements_made.append(f"Added power word: {word}")
                added_power_words = True
                break

        if not added_power_words:
            optimized_content = "🚨 " + optimized_content
            improvements_made.append("Added attention-grabbing element")

    # Calculate improvement metrics
    original_metrics = analyze_content_quality(original_content)
    optimized_metrics = analyze_content_quality(optimized_content)

    comparison = {
        "readability": {
            "original": original_metrics["readability"],
            "optimized": optimized_metrics["readability"],
            "improvement": f"+{optimized_metrics['readability'] - original_metrics['readability']:.1f}"
        },
        "engagement": {
            "original": original_metrics["engagement_score"],
            "optimized": optimized_metrics["engagement_score"],
            "improvement": f"+{optimized_metrics['engagement_score'] - original_metrics['engagement_score']:.1f}"
        },
        "seo": {
            "original": original_metrics["seo_score"],
            "optimized": optimized_metrics["seo_score"],
            "improvement": f"+{optimized_metrics['seo_score'] - original_metrics['seo_score']:.1f}"
        }
    }

    return {
        "optimized_text": optimized_content,
        "improvements": improvements_made,
        "optimization_goal": optimization_goal,
        "platform": platform,
        "comparison": comparison,
        "techniques_applied": strategy["techniques"][:len(improvements_made)],
        "performance_boost_estimate": f"{len(improvements_made) * 10 - 15}% improvement expected"
    }
