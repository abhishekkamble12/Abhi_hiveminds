from typing import List, Dict, Any

class VideoProcessingService:
    @staticmethod
    def detect_scenes(file_url: str, duration: float) -> List[Dict[str, Any]]:
        # Simulate scene detection cuts
        return [
            {
                "start_time": 0.0,
                "end_time": 3.5,
                "scene_type": "intro",
                "confidence": 0.95,
                "description": "Opening hook with presenter"
            },
            {
                "start_time": 3.5,
                "end_time": 45.2,
                "scene_type": "content",
                "confidence": 0.88,
                "description": "Main features overview walkthrough"
            },
            {
                "start_time": 45.2,
                "end_time": 58.0,
                "scene_type": "outro",
                "confidence": 0.91,
                "description": "Outro call to action and social handles"
            }
        ]

    @staticmethod
    def extract_audio(file_url: str) -> str:
        # Simulate audio extraction file path
        return file_url.replace("/videos/", "/audio/").replace(".mp4", ".wav")

    @staticmethod
    def generate_captions_from_audio(audio_path: str) -> List[Dict[str, Any]]:
        # Return mock transcript tokens with timings
        return [
            {"text": "Welcome to AI Media OS", "start": 0.5, "end": 2.5},
            {"text": "HiveMind helps you automate and curate content", "start": 3.0, "end": 6.8},
            {"text": "Let's check out the analytics dashboard", "start": 7.2, "end": 10.0}
        ]

    @staticmethod
    def select_thumbnail(file_url: str, scenes: List[Dict[str, Any]]) -> Dict[str, Any]:
        # Return mock chosen thumbnail frame
        return {
            "frame_time": 5.2,
            "score": 0.96,
            "has_face": True,
            "confidence": 0.92
        }

    @staticmethod
    def get_export_presets() -> List[Dict[str, Any]]:
        return [
            {"platform": "instagram", "aspect_ratio": "9:16", "resolution": "1080x1920"},
            {"platform": "tiktok", "aspect_ratio": "9:16", "resolution": "1080x1920"},
            {"platform": "youtube", "aspect_ratio": "16:9", "resolution": "1920x1080"},
            {"platform": "linkedin", "aspect_ratio": "1:1", "resolution": "1080x1080"}
        ]
