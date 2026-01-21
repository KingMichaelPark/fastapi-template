from fastapi import FastAPI

from api.routes import home

app = FastAPI(title="API")

app.include_router(home.router)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)  # noqa: S104
