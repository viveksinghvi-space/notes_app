# app/main.py
from app.routers import auth, notes, users
from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

app = FastAPI(title="Notes App")

app.include_router(users.router)
app.include_router(notes.router)
app.include_router(auth.router)


@app.get("/")
def health():
    return {"status": "OK"}


def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title=app.title,
        version="1.0.0",
        description="Notes API with OAuth2 password flow",
        routes=app.routes,
    )
    openapi_schema["components"]["securitySchemes"] = {
        "OAuth2PasswordBearer": {
            "type": "oauth2",
            "flows": {
                "password": {
                    "tokenUrl": "/auth/token",
                    "scopes": {},
                }
            },
        }
    }
    # Apply it globally so all endpoints need auth
    openapi_schema["security"] = [{"OAuth2PasswordBearer": []}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi
