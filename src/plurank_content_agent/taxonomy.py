from typing import Literal

ContentType = Literal["text", "image", "video"]

CATEGORIES: dict[str, str] = {
    "medical-beauty": "Clinics, dermatology, aesthetic treatment, K-beauty medical tourism",
    "b2b-saas": "B2B software, workflow automation, analytics, enterprise adoption",
    "local-commerce": "Local stores, restaurants, service providers, neighborhood demand",
    "consumer-brand": "DTC products, lifestyle, retail launches, creator-led awareness",
    "public-sector": "Government, NGO, public information, citizen-facing education",
}

CHANNELS: dict[str, str] = {
    "instagram": "Visual-first social posts and short captions",
    "linkedin": "Executive, B2B, and thought-leadership content",
    "blog": "Long-form SEO and GEO-friendly educational content",
    "email": "Lifecycle, newsletter, and conversion copy",
    "youtube-shorts": "Short-form vertical video concepts",
}

CONTENT_TYPES: tuple[ContentType, ...] = ("text", "image", "video")


def normalize_category(category: str | None) -> str:
    if not category:
        return "consumer-brand"
    key = category.strip().lower()
    return key if key in CATEGORIES else "consumer-brand"


def normalize_channel(channel: str | None) -> str:
    if not channel:
        return "instagram"
    key = channel.strip().lower()
    return key if key in CHANNELS else "instagram"
