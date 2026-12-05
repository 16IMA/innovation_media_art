from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="IMA API",
    description="API del proyecto Innovation Media Art",
    version="0.1.0",
)


new_id = max(
    (article["id"] for article in articles),
    default=0
) + 1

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


class Article(BaseModel):
    id: int
    title: str
    author: str
    published: bool


class ArticleCreate(BaseModel):
    title: str
    author: str
    published: bool


class ArticleResponse(BaseModel):
    id: int
    title: str
    author: str
    published: bool


class ArticleUpdate(BaseModel):
    title: str | None = None
    author: str | None = None
    published: bool | None = None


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

@app.get("/articles", response_model=list[Article])
def get_articles() -> list[Article]:
    return articles

@app.get("/articles/{article_id}", response_model=Article)
def get_article(article_id: int) -> Article:
    for article in articles:
        if article["id"] == article_id:
            return article

    raise HTTPException(
        status_code=404,
        detail="Article not found"
    )

@app.post("/articles", response_model=ArticleResponse, status_code=201)
def create_article(article: ArticleCreate) -> ArticleResponse:

    new_article = {
        "id": len(articles) + 1,
        "title": article.title,
        "author": article.author,
        "published": article.published
    }

    articles.append(new_article)

    return new_article    