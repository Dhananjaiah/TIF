"""
Sentiment analysis using VADER — fast, no GPU needed, works well on
informal/mixed Telugu-English (Tenglish) text.
"""

import logging

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

log = logging.getLogger(__name__)

VADER = SentimentIntensityAnalyzer()

# Boost VADER with domain-specific positive terms common in Tenglish comments
DOMAIN_LEXICON = {
    "chepparu": 1.5,
    "chesaru": 1.5,
    "chala": 0.8,
    "superb": 2.0,
    "excellent": 2.0,
    "nijam": 1.5,
    "thankful": 2.0,
    "gratitude": 2.0,
    "placed": 2.0,
    "selected": 2.0,
    "hired": 2.0,
    "cracked": 1.8,
    "cleared": 1.8,
    "hike": 1.5,
    "joined": 1.5,
    "awesome": 2.0,
}

VADER.lexicon.update(DOMAIN_LEXICON)


class SentimentAnalyzer:
    def analyze(self, text: str) -> tuple:
        """Returns (label, compound_score)."""
        if not text or not text.strip():
            return "neutral", 0.0
        scores = VADER.polarity_scores(text)
        compound = scores["compound"]
        if compound >= 0.05:
            return "positive", round(compound, 3)
        if compound <= -0.05:
            return "negative", round(compound, 3)
        return "neutral", round(compound, 3)

    def analyze_all(self, comments: list) -> list:
        pos = neg = neu = 0
        for c in comments:
            label, score = self.analyze(c.get("comment_text", ""))
            c["sentiment"] = label
            c["sentiment_score"] = score
            if label == "positive":
                pos += 1
            elif label == "negative":
                neg += 1
            else:
                neu += 1
        log.info(f"Sentiment — positive: {pos}, neutral: {neu}, negative: {neg}")
        return comments
