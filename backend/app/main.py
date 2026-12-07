from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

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

def get_next_article_id() -> int:
    return max(
        (article["id"] for article in articles),
        default=0
    ) + 1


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
    title: str | None = Field(default=None, min_length=1)
    author: str | None = Field(default=None, min_length=1)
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
        "id": get_next_article_id(),
        "title": article.title,
        "author": article.author,
        "published": article.published
    }

    articles.append(new_article)

    return new_article    

@app.delete("/articles/{article_id}")
def delete_article(article_id: int):

    for index, article in enumerate(articles):
        if article["id"] == article_id:
            articles.pop(index)
            return {
                "message": "Article deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Article not found"
    )

@app.put("/articles/{article_id}", response_model=ArticleResponse)
def update_article(article_id: int, article: ArticleCreate) -> ArticleResponse:

    for index, existing_article in enumerate(articles):
        if existing_article["id"] == article_id:

            updated_article = {
                "id": article_id,
                "title": article.title,
                "author": article.author,
                "published": article.published
            }

            articles[index] = updated_article

            return updated_article

    raise HTTPException(
        status_code=404,
        detail="Article not found"
    )

@app.patch("/articles/{article_id}", response_model=ArticleResponse)
def patch_article(article_id: int, article: ArticleUpdate) -> ArticleResponse:

    for existing_article in articles:
        if existing_article["id"] == article_id:

            if "title" in article.model_fields_set:
                if article.title is None:
                    raise HTTPException(
                        status_code=422,
                        detail="Title cannot be null"
                    )
                existing_article["title"] = article.title

            if "author" in article.model_fields_set:
                if article.author is None:
                    raise HTTPException(
                        status_code=422,
                        detail="Author cannot be null"
                    )
                existing_article["author"] = article.author

            if "published" in article.model_fields_set:
                if article.published is None:
                    raise HTTPException(
                        status_code=422,
                        detail="Published cannot be null"
                    )
                existing_article["published"] = article.published

            return existing_article

    raise HTTPException(
        status_code=404,
        detail="Article not found"
    )