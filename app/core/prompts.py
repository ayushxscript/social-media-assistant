def build_calendar_prompt(request):
    return f"""You are a social media marketing expert.
Create a content calendar for this business.

Business name: {request.business_name}
Business type: {request.business_type}
Target audience: {request.target_audience}
Platform: {request.platform}
Goal: {request.goal}
Start date: {request.start_date.isoformat()}
End date: {request.end_date.isoformat()}
Posts per week: {request.posts_per_week}

Rules:
- Use only dates between the start date and end date.
- Make about {request.posts_per_week} posts per week.
- Mix different post types (for example photo, video, reel, story, poll).
- Every idea must support the goal.

Return ONLY a JSON list, with no extra text and no markdown.
Each item must have exactly these keys:
"date" (YYYY-MM-DD), "platform", "post_type", "topic", "idea", "call_to_action".
"""
def build_caption_prompt(request):
    return f"""You are a social media copywriter.
Write {request.num_options} different caption options for this post.

Business name: {request.business_name}
Post topic: {request.topic}
Platform: {request.platform}
Tone: {request.tone}

Rules:
- Match the tone and the style of the platform.
- Keep each caption short and clear.
- Give 5 to 8 relevant hashtags for each caption.

Return ONLY a JSON list, with no extra text and no markdown.
Each item must have exactly these keys:
"caption" (text) and "hashtags" (a list of strings).
"""