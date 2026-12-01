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

