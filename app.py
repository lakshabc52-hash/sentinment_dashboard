from flask import Flask, render_template, request
from scraper import get_reviews
from sentiment import analyze_sentiment
import plotly.express as px
import os

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    product_url = request.form["product_url"].strip()

    if product_url == "":
        return render_template("index.html", error="Please enter a Product URL.")

    try:
        reviews = get_reviews(product_url)
    except ValueError as e:
        return render_template("index.html", error=str(e), product_url=product_url)
    except RuntimeError as e:
        return render_template("index.html", error=str(e), product_url=product_url)
    except Exception:
        return render_template(
            "index.html",
            error="Something went wrong while fetching reviews. Please check the URL and try again.",
            product_url=product_url
        )

    if len(reviews) == 0:
        return render_template(
            "index.html",
            error="No reviews found on this page.",
            product_url=product_url
        )

    try:
        results = analyze_sentiment(reviews)
    except Exception:
        return render_template(
            "index.html",
            error="Failed to analyze sentiment for the retrieved reviews.",
            product_url=product_url
        )

    positive = sum(1 for r in results if r["sentiment"] == "Positive")
    negative = sum(1 for r in results if r["sentiment"] == "Negative")
    neutral = sum(1 for r in results if r["sentiment"] == "Neutral")

    labels = ["Positive", "Negative", "Neutral"]
    values = [positive, negative, neutral]

    bar_chart = px.bar(x=labels, y=values, title="Sentiment Distribution").to_html(full_html=False)
    pie_chart = px.pie(names=labels, values=values, title="Sentiment Distribution").to_html(full_html=False)

    return render_template(
        "index.html",
        results=results,
        total_reviews=len(results),
        bar_chart=bar_chart,
        pie_chart=pie_chart,
        product_url=product_url
    )


if __name__ == "__main__":
    debug_mode = os.environ.get("FLASK_DEBUG", "True") == "True"
    app.run(debug=debug_mode)