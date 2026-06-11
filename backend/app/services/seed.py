from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from passlib.context import CryptContext
import random

from app.models.user import User, UserProfile
from app.models.helmet import Helmet, HelmetDesign
from app.models.race import Race, RaceResult, LapTime
from app.models.performance import PerformanceMetric, SystemMetric
from app.models.content import Content, Campaign, SocialPost
from app.models.brand import Brand
from app.models.generated_post import GeneratedPost
from app.models.engagement_metric import EngagementMetric
from app.models.article import Article, ArticleTag
from app.models.user_preferences import UserPreferences

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def seed_database(db: Session):
    # Check if already seeded
    if db.query(User).filter(User.username == "racing_driver").first():
        print("INFO: Database already seeded.")
        return

    print("INFO: Seeding database with recruiter-ready demo data...")

    # 1. Create Default User
    hashed_password = pwd_context.hash("secure_password")
    user = User(
        id=1,
        username="racing_driver",
        email="driver@racing.com",
        hashed_password=hashed_password,
        is_active=True,
        full_name="Alex Speedster",
        bio="Motorsport driver & AI content creator. Pushing boundaries on and off the track.",
        location="Monaco",
        website="https://alexspeedster.com",
        instagram_url="https://instagram.com/alexspeedster",
        twitter_url="https://twitter.com/alexspeedster",
        newsletter_subscribed=True,
        notifications_enabled=True,
        theme_preference="dark",
        created_at=datetime.utcnow() - timedelta(days=60)
    )
    db.add(user)
    db.flush()

    # 2. Create User Profile & Preferences
    profile = UserProfile(
        user_id=user.id,
        interests=["AI", "Formula 1", "Motorsports", "Technology"],
        read_time_avg=145.2,
        engagement_preference="high"
    )
    db.add(profile)

    prefs = UserPreferences(
        user_id=user.id,
        keywords=["Formula 1", "AI", "Technology", "Telemetry"],
        categories=["Sports", "Technology", "Business"]
    )
    db.add(prefs)

    # 3. Create Helmets
    helmets_data = [
        {
            "id": 1,
            "name": "CHROME EDITION",
            "description": "Mirror finish with racing stripes",
            "color": "from-gray-400 to-gray-600",
            "accent": "racing-lime",
            "season": "2026",
            "is_featured": True,
            "is_championship_helmet": True,
            "races_used": 18,
            "wins_with_helmet": 8,
            "weight": 1.25
        },
        {
            "id": 2,
            "name": "NEON NIGHTS",
            "description": "Glow-in-the-dark racing design",
            "color": "from-racing-lime to-green-400",
            "accent": "racing-lime",
            "season": "2025",
            "is_featured": True,
            "is_championship_helmet": False,
            "races_used": 10,
            "wins_with_helmet": 4,
            "weight": 1.22
        },
        {
            "id": 3,
            "name": "PAPAYA DREAM",
            "description": "Classic heritage orange styling",
            "color": "from-papaya to-red-500",
            "accent": "papaya",
            "season": "2025",
            "is_featured": False,
            "is_championship_helmet": False,
            "races_used": 6,
            "wins_with_helmet": 2,
            "weight": 1.28
        }
    ]

    for h in helmets_data:
        helmet = Helmet(**h)
        db.add(helmet)
        # Add a design layer
        design = HelmetDesign(
            helmet_id=h["id"],
            name="Base Decal",
            design_type="vinyl",
            layer_order=1,
            image_path=f"/designs/helmet_{h['id']}_layer_1.png"
        )
        db.add(design)

    # 4. Create Races
    races_data = [
        {
            "id": 1,
            "name": "Monaco Grand Prix",
            "circuit": "Circuit de Monaco",
            "race_date": datetime.utcnow() - timedelta(days=2),
            "season": 2026,
            "round_number": 5,
            "is_completed": True
        },
        {
            "id": 2,
            "name": "Spanish Grand Prix",
            "circuit": "Circuit de Barcelona-Catalunya",
            "race_date": datetime.utcnow() + timedelta(days=14),
            "season": 2026,
            "round_number": 6,
            "is_completed": False
        }
    ]

    for r in races_data:
        race = Race(**r)
        db.add(race)
        db.flush()

        if r["is_completed"]:
            # Add Race Result for Demo Driver
            result = RaceResult(
                race_id=race.id,
                driver_name="Demo Driver",
                starting_position=3,
                position=1,
                points=26.0,
                fastest_lap=True,
                podium_finish=True
            )
            db.add(result)
            
            # Add some lap times
            for lap in range(1, 11):
                lap_time = LapTime(
                    race_id=race.id,
                    driver_name="Demo Driver",
                    lap_number=lap,
                    lap_time_seconds=75.123 + random.uniform(-1.5, 2.0)
                )
                db.add(lap_time)

    # 5. Create Performance Metrics
    for i in range(10):
        metric = PerformanceMetric(
            metric_type="lcp",
            value=0.75 + random.uniform(-0.1, 0.2),
            measured_at=datetime.utcnow() - timedelta(hours=i)
        )
        db.add(metric)

        sys_metric = SystemMetric(
            cpu_usage=20.0 + random.uniform(0, 15),
            memory_usage=65.0 + random.uniform(0, 5),
            disk_usage=45.8,
            network_latency=12.0 + random.uniform(-2, 3),
            measured_at=datetime.utcnow() - timedelta(hours=i)
        )
        db.add(sys_metric)

    # 6. Create Content & Campaign
    campaign = Campaign(
        id=1,
        name="Chrome Helmet Launch",
        description="Social media hype campaign for the new signature Chrome Edition helmet design reveal.",
        campaign_type="Product Launch",
        status="active",
        is_featured=True
    )
    db.add(campaign)

    post = SocialPost(
        id=1,
        platform="instagram",
        post_type="image",
        content="Chrome Edition is finally here. Custom designed for speed and style. 🏆🏁",
        likes_count=1240,
        comments_count=145,
        shares_count=82,
        views_count=15400,
        is_featured=True
    )
    db.add(post)

    # 7. Create Brand (AI Media OS Module)
    brand = Brand(
        id=1,
        user_id=user.id,
        name="Speedster Racing",
        keywords=["Formula 1", "AI Telemetry", "Motorsports", "Speed"],
        tone="energetic",
        audience_persona={"age": "18-35", "interests": ["Sim Racing", "F1", "Engineering"]},
        platforms=["instagram", "twitter", "linkedin"],
        visual_identity={"primary_color": "#FF5733", "secondary_color": "#000000"}
    )
    db.add(brand)
    db.flush()

    # 8. Create Generated Post & Engagement
    gen_post = GeneratedPost(
        id=1,
        brand_id=brand.id,
        platform="twitter",
        caption="Analyzing the telemetry data with our new AI closed-loop system shows an average lap time reduction of 0.3s! 📈🏁",
        hashtags=["#AITelemetry", "#Formula1", "#Speedster"],
        cta="Check out the full performance report here.",
        published=True,
        published_at=datetime.utcnow() - timedelta(hours=12),
        post_id="twitter_post_101"
    )
    db.add(gen_post)
    db.flush()

    metric = EngagementMetric(
        brand_id=brand.id,
        post_id=gen_post.id,
        likes=354,
        comments=42,
        shares=18,
        impressions=5200,
        click_through_rate=4.5,
        sentiment="positive"
    )
    db.add(metric)

    # 9. Create Articles (AI News Feed Module)
    articles_data = [
        {
            "id": 1,
            "title": "FastAPI and SQLAlchemy: Building Resilient Microservices",
            "body": "Developing modular APIs with FastAPI allows developers to enforce clean concerns separation. By integrating SQLAlchemy asynchronously, performance bottlenecks can be completely bypassed.",
            "source": "Software Engineer Daily",
            "source_url": "https://softwareengineeringdaily.com/fastapi-sqlalchemy",
            "category": "Technology",
            "author": "Code Master"
        },
        {
            "id": 2,
            "title": "Red Bull Racing Unveils Advanced Wind Tunnel Simulators",
            "body": "Using computational fluid dynamics and scale models, the team claims the new simulator increases correlation accuracy by 14%.",
            "source": "F1 Chronicle",
            "source_url": "https://f1chronicle.com/redbull-simulator",
            "category": "Sports",
            "author": "Hamilton Speed"
        }
    ]

    for a in articles_data:
        article = Article(**a)
        db.add(article)
        db.flush()

        tag = ArticleTag(
            article_id=article.id,
            tag="AI" if a["id"] == 1 else "Racing",
            tag_type="topic",
            confidence=0.98
        )
        db.add(tag)

    db.commit()
    print("SUCCESS: Database seeding complete.")
