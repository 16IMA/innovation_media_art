from fastapi import FastAPI

app = FastAPI(
    title="IMA API",
    description="API del proyecto Innovation Media Art",
    version="0.1.0",
)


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