from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="IMA API",
    description="API del proyecto Innovation Media Art",
    version="0.1.0",
)

articles = [
    {
        "id": 1,
        "title": "El arte digital contemporáneo",
        "author": "IMA",
        "published": True
    },
    {
        "id": 2,
        "title": "Inteligencia artificial y creatividad",
        "author": "IMA",
        "published": True
    },
    {
        "id": 3,
        "title": "Nuevas narrativas digitales",
        "author": "IMA",
        "published": False
    }
]





@app.get("/")
def root():
    return {"message": "IMA API funcionando"
    }

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "IMA API está operativa"
    }

@app.get("/about")
def about():
    return {
        "project": "Innovation Media Art",
        "description": "Plataforma digital de arte, cultura e innovación",
        "version": "0.1.0"
    }

@app.get("/articles")
def get_articles() -> list[dict]:
    return articles

@app.get("/articles/{article_id}")
def get_article(article_id: int) -> dict:
    for article in articles:
        if article["id"] == article_id:
            return article

    raise HTTPException(
        status_code=404,
        detail="Article not found"
    )