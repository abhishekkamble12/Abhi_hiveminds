import httpx
import logging
from typing import List, Dict, Any
from app.core.config import settings

logger = logging.getLogger(__name__)

class NewsService:
    def __init__(self):
        self.api_key = settings.NEWS_API_KEY
        self.base_url = "https://newsapi.org/v2"

    async def fetch_news_by_keyword(self, keyword: str, sort_by: str = "publishedAt", page_size: int = 20) -> List[Dict[str, Any]]:
        if self.api_key:
            try:
                async with httpx.AsyncClient() as client:
                    response = await client.get(
                        f"{self.base_url}/everything",
                        params={
                            "q": keyword,
                            "sortBy": sort_by,
                            "pageSize": page_size,
                            "apiKey": self.api_key,
                            "language": "en"
                        },
                        timeout=5.0
                    )
                    if response.status_code == 200:
                        data = response.json()
                        articles = data.get("articles", [])
                        return self._map_newsapi_articles(articles)
            except Exception as e:
                logger.error(f"Error fetching from NewsAPI: {e}")
        
        # Fallback Mock Data
        return self._generate_mock_news(keyword, page_size)

    async def fetch_trending_news(self, country: str = "us", page_size: int = 20) -> List[Dict[str, Any]]:
        if self.api_key:
            try:
                async with httpx.AsyncClient() as client:
                    response = await client.get(
                        f"{self.base_url}/top-headlines",
                        params={
                            "country": country,
                            "pageSize": page_size,
                            "apiKey": self.api_key
                        },
                        timeout=5.0
                    )
                    if response.status_code == 200:
                        data = response.json()
                        articles = data.get("articles", [])
                        return self._map_newsapi_articles(articles)
            except Exception as e:
                logger.error(f"Error fetching trending from NewsAPI: {e}")

        # Fallback Mock Data
        return self._generate_mock_news("trending", page_size)

    def categorize_article(self, title: str, description: str) -> str:
        text = f"{title} {description}".lower()
        if any(w in text for w in ["racing", "motorsport", "formula1", "f1", "nascar", "grand prix"]):
            return "Sports"
        elif any(w in text for w in ["ai", "artificial intelligence", "chatgpt", "gpu", "neural", "robot"]):
            return "Technology"
        elif any(w in text for w in ["market", "funding", "startup", "vc", "stocks", "finance"]):
            return "Business"
        elif any(w in text for w in ["research", "discovery", "space", "science", "physics"]):
            return "Science"
        elif any(w in text for w in ["health", "medical", "vaccine", "doctor"]):
            return "Health"
        elif any(w in text for w in ["movie", "actor", "celebrity", "entertainment", "music"]):
            return "Entertainment"
        elif any(w in text for w in ["politics", "election", "government", "senate"]):
            return "Politics"
        return "General"

    def calculate_relevance_score(self, user_interests: List[str], title: str, description: str) -> float:
        if not user_interests:
            return 0.5  # default
        
        text = f"{title} {description}".lower()
        matches = sum(1 for interest in user_interests if interest.lower() in text)
        score = matches / len(user_interests)
        # return normalized score between 0.0 and 1.0 (to match route's expectations which then multiplies by 100)
        return min(max(score, 0.1), 1.0)

    def summarize_article(self, content: str) -> str:
        if not content:
            return "No content available to summarize."
        # Generate a realistic 2-sentence summary
        sentences = [s.strip() for s in content.split(".") if s.strip()]
        if len(sentences) >= 2:
            return f"{sentences[0]}. {sentences[1]}."
        return content

    def _map_newsapi_articles(self, articles: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        mapped = []
        for i, art in enumerate(articles):
            mapped.append({
                "id": i + 1,
                "title": art.get("title", "No Title"),
                "description": art.get("description", "No Description Available"),
                "content": art.get("content", ""),
                "url": art.get("url", "https://example.com"),
                "source": art.get("source", {}).get("name", "Unknown Source"),
                "image_url": art.get("urlToImage"),
                "published_at": art.get("publishedAt"),
                "author": art.get("author"),
                "category": self.categorize_article(art.get("title", ""), art.get("description", ""))
            })
        return mapped

    def _generate_mock_news(self, keyword: str, limit: int) -> List[Dict[str, Any]]:
        mocks = [
            {
                "id": 1,
                "title": f"The Future of AI in Motorsports and Racing Telemetry",
                "description": "How modern F1 teams are utilizing advanced AI neural networks to predict tire degradation and lap performance in real time.",
                "content": "Formula 1 teams are leading tech adoption by integrating real-time telemetry pipelines. By deploying predictive AI models on raw sensor streams, race strategists can gain an edge on track.",
                "url": "https://motorsport-ai-demo.com/article1",
                "source": "Motorsport Tech",
                "published_at": "2026-06-11T12:00:00Z",
                "author": "Marcus Vroom",
                "category": "Technology"
            },
            {
                "id": 2,
                "title": "Startup Tech Raises $50M to Revolutionize Video Curation Engine",
                "description": "A new media intelligence startup has closed its Series A to expand automated video editing and cross-platform publishing pipelines.",
                "content": "AI Media OS creator HiveMind recently announced its funding round. The platform allows creators to instantly upload and crop videos for TikTok and Reels, running on cloud GPU arrays.",
                "url": "https://creator-economy-news.com/article2",
                "source": "TechCrunch",
                "published_at": "2026-06-10T14:30:00Z",
                "author": "Sarah Hack",
                "category": "Business"
            },
            {
                "id": 3,
                "title": "Global Championship: Driver Clinches Pole Position in Thrilling Qualy",
                "description": "A wet qualifying session sees the championship leader take pole in the final seconds of Q3.",
                "content": "Heavy rain disrupted the qualifying session, forcing teams onto intermediate tires. The local driver put in a purple final sector to secure the first grid position for tomorrow's race.",
                "url": "https://racing-news-network.com/article3",
                "source": "Grand Prix Hub",
                "published_at": "2026-06-11T16:00:00Z",
                "author": "Hamilton Speed",
                "category": "Sports"
            },
            {
                "id": 4,
                "title": "NLP Innovation: Transformer Models Achieving 99% accuracy in Sentiment Analysis",
                "description": "Researchers deploy a new lightweight transformer model designed specifically for low-resource languages.",
                "content": "A team of researchers has open-sourced a new BERT-based model. It runs locally in web browsers and achieves state-of-the-art results on benchmark dataset tasks.",
                "url": "https://science-daily-journal.com/article4",
                "source": "AI Science Monthly",
                "published_at": "2026-06-09T10:15:00Z",
                "author": "Dr. Alan Turing",
                "category": "Science"
            }
        ]
        
        # Filter mock news based on keyword if applicable
        keyword_lower = keyword.lower()
        filtered = []
        if keyword_lower != "trending" and keyword_lower != "all":
            filtered = [m for m in mocks if keyword_lower in m["title"].lower() or keyword_lower in m["description"].lower()]
        
        if not filtered:
            filtered = mocks
            
        # Repeat or slice to match requested limit
        result = []
        for i in range(limit):
            mock_item = filtered[i % len(filtered)].copy()
            mock_item["id"] = i + 1
            result.append(mock_item)
            
        return result
