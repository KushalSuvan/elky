from elasticsearch import Elasticsearch
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

es = Elasticsearch("http://localhost:9200")

resp = es.search(
    index="index-*",
    size=10000,
    query={
        "range": {
            "@timestamp": {
                "gte": "now-1d"
            }
        }
    }
)

docs = [hit["_source"] for hit in resp["hits"]["hits"]]

gold_field = "message"
values = [d[gold_field] for d in docs if gold_field in d]

analyzer = SentimentIntensityAnalyzer()

results = []

for msg in values:
    score = analyzer.polarity_scores(msg)
    compound = score["compound"]

    if compound <= -0.3:
        sentiment = "negative"
        severity = "incident"
    elif compound < 0.3:
        sentiment = "neutral"
        severity = "info"
    else:
        sentiment = "positive"
        severity = "normal"

    results.append({
        "message": msg,
        "sentiment": sentiment,
        "severity": severity,
        "score": compound
    })

print(results[:5])

for r in results:
    if r["severity"] == "incident":
        es.index(
            index="ml-sentiment-incidents",
            document={
                "@timestamp": "now",
                "message": r["message"],
                "sentiment": r["sentiment"],
                "severity": r["severity"],
                "score": r["score"]
            }
        )
