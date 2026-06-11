from typing import List, Dict, Any

class ContentGenerationService:
    @staticmethod
    def generate_caption(brand_dict: Dict[str, Any], platform: str) -> str:
        name = brand_dict.get("name", "our brand")
        tone = brand_dict.get("tone", "professional")
        keywords = brand_dict.get("keywords", [])
        keyword_str = f" emphasizing {', '.join(keywords)}" if keywords else ""
        
        captions = {
            "instagram": f"📸 Elevate your visual game with {name}! In a world full of noise, we bring a refined {tone} focus{keyword_str}. Let's push boundary markers together. #innovation",
            "linkedin": f"👔 I'm excited to share how {name} is changing the paradigm. Our strategy is built on a {tone} approach{keyword_str}, helping our partners scale effectively. What are your thoughts on this trend?",
            "twitter": f"🚀 Quick thought: {name} is scaling boundaries using a {tone} framework{keyword_str}. Keep an eye on this space. 📈",
            "default": f"✨ Welcome to {name}! Discover our {tone} content strategies{keyword_str}. Designed for excellence."
        }
        return captions.get(platform.lower(), captions["default"])

    @staticmethod
    def generate_hashtags(brand_dict: Dict[str, Any], platform: str) -> List[str]:
        keywords = brand_dict.get("keywords", ["marketing", "growth"])
        hashtags = [f"#{kw.replace(' ', '')}" for kw in keywords]
        hashtags.extend(["#AI", "#HiveMind", f"#{platform.capitalize()}"])
        return list(set(hashtags))[:5]

    @staticmethod
    def generate_cta(brand_dict: Dict[str, Any], platform: str) -> str:
        ctas = {
            "instagram": "👉 Link in bio to learn more!",
            "linkedin": "👇 Read the full case study in the comments below.",
            "twitter": "👇 Check it out:",
            "default": "👉 Get started today!"
        }
        return ctas.get(platform.lower(), ctas["default"])

    @staticmethod
    def refine_prompt(engagement_data: List[Dict[str, Any]]) -> List[str]:
        # Simple analysis recommendations
        recommendations = [
            "Use shorter captions for higher click-through rates.",
            "Integrate emojis related to tech to boost engagement by 15%.",
            "Post around 3:00 PM on weekdays for maximum impressions."
        ]
        return recommendations
