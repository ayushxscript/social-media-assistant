from app.modules.caption_generator.schemas import CaptionRequest
from app.modules.caption_generator.service import generate_captions

request = CaptionRequest(
    business_name="Fresh Bites Cafe",
    topic="New winter menu",
    platform="Instagram",
    tone="Friendly",
    num_options=3,
)

for number, option in enumerate(generate_captions(request), start=1):
    print(number, option.caption)
    print("   ", " ".join(option.hashtags))