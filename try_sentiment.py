from app.modules.sentiment_analysis.predict import predict_comments, summarize

comments = [
    "Loved the new menu, the coffee was amazing!",
    "Worst service ever, I waited an hour.",
    "It was okay, nothing special.",
    "Not bad at all",
    "Waste of money",
    "The cafe opens at 9 am.",
    "Absolutely terrible, I will never come back",
    "Great vibes and friendly staff",
]

results = predict_comments(comments)

for item in results:
    print(item["label"].ljust(9), item["confidence"], "|", item["comment"])

counts, observation = summarize(results)
print()
print(counts)
print(observation)