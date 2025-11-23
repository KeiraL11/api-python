"""
A Python-only tech news web app.
- Backend API: /api/news (JSON)
- Frontend: / (HTML generated directly in Python)
"""

from flask import Flask, jsonify
import feedparser

app = Flask(__name__)

# Technology RSS feeds
TECH_FEEDS = [
    {"name": "TechCrunch", "url": "https://techcrunch.com/feed/"},
    {"name": "The Verge", "url": "https://www.theverge.com/rss/index.xml"},
    {"name": "Wired", "url": "https://www.wired.com/feed/rss"},
]

def fetch_news():
    """
    Fetch articles from all feeds.
    Returns a list of dicts with title, link, source.
    """
    items = []
    for feed in TECH_FEEDS:
        parsed = feedparser.parse(feed["url"])
        for entry in parsed.entries[:5]:  # first 5 articles per feed
            items.append({
                "title": entry.get("title", "No title"),
                "link": entry.get("link", ""),
                "source": feed["name"]
            })
    return items

@app.route("/api/news")
def api_news():
    """
    API route: returns JSON list of recent articles.
    """
    return jsonify(fetch_news())

@app.route("/")
def index():
    """
    Frontend route: generates HTML directly in Python.
    """
    articles = fetch_news()

    # Build HTML string manually
    html = "<!doctype html><html><head><meta charset='utf-8'>"
    html += "<title>Recent Technology News</title></head><body>"
    html += "<h1>Recent Technology News</h1><ul>"

    for article in articles:
        html += f"<li><a href='{article['link']}' target='_blank'>{article['title']}</a> ({article['source']})</li>"

    html += "</ul></body></html>"
    return html

if __name__ == "__main__":
    app.run(debug=True)