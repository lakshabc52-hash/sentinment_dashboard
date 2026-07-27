import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon')

sia = SentimentIntensityAnalyzer()


def analyze_sentiment(reviews):
    results = []

    for review in reviews:
        if not review or not review.strip():
            continue

        score = sia.polarity_scores(review)
        compound = score["compound"]

        if compound >= 0.05:
            sentiment = "Positive"
        elif compound <= -0.05:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        results.append({
            "review": review,
            "sentiment": sentiment
        })

    return results