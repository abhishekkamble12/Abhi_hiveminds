from sqlalchemy import Column, Integer, String, JSON
from app.core.database import Base

class Brand(Base):
    __tablename__ = "brands"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, default=1)
    name = Column(String, index=True, nullable=False)
    keywords = Column(JSON, default=list)
    tone = Column(String, nullable=True)
    audience_persona = Column(JSON, default=dict)
    platforms = Column(JSON, default=list)
    visual_identity = Column(JSON, default=dict)

    def dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "name": self.name,
            "keywords": self.keywords,
            "tone": self.tone,
            "audience_persona": self.audience_persona,
            "platforms": self.platforms,
            "visual_identity": self.visual_identity
        }
