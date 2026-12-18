from datetime import date

from app.modules.content_calendar.schemas import CalendarRequest
from app.modules.content_calendar.service import generate_calendar

request = CalendarRequest(
    business_name="Fresh Bites Cafe",
    business_type="Cafe",
    target_audience="College students",
    platform="Instagram",
    goal="Increase footfall",
    start_date=date(2026, 12, 21),
    end_date=date(2026, 12, 27),
    posts_per_week=4,
)

for post in generate_calendar(request):
    print(post.date, "|", post.post_type, "|", post.topic)