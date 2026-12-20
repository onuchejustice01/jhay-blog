
import os
import django
import sqlite3
from pathlib import Path

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from blogSiteApp.models import Article

# Open the original SQLite database
database_path = Path(__file__).resolve().parent / "db.sqlite3"

sqlite_connection = sqlite3.connect(database_path)
sqlite_connection.row_factory = sqlite3.Row

# Retrieve the missing article
article = sqlite_connection.execute(
    """
    SELECT title, content, slug, date_published
    FROM blogSiteApp_article
    WHERE slug = ?
    """,
    ("javascript-everything-you-need-to-get-started",)
).fetchone()

sqlite_connection.close()

if article is None:
    print("Article not found in SQLite.")
else:
    # Save the article into Neon PostgreSQL
    saved_article, created = Article.objects.update_or_create(
        slug=article["slug"],
        defaults={
            "title": article["title"],
            "content": article["content"],
            "date_published": article["date_published"],
        }
    )

    print("Article transferred:", saved_article.title)
    print("Created:", created)
    print("Content length:", len(saved_article.content))
