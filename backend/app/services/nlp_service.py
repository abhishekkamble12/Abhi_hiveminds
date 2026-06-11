class NLPService:
    @staticmethod
    def extract_keywords(text: str) -> list:
        # Simple token extraction
        words = [w.strip(".,!?\"'()").lower() for w in text.split()]
        return list(set([w for w in words if len(w) > 4]))[:10]
