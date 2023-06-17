import uvicorn
from fastapi import FastAPI
from concurrent.futures import ThreadPoolExecutor
from fastapi.staticfiles import StaticFiles
from core import settings
from register.cors import register_cors
from register.exception import register_exception
from register.middleware import register_middleware
from register.app import register_app
from register.router import register_router
from db.init import create_tables

app = FastAPI(title=settings.PROJECT_TITLE,
              description=settings.PROJECT_DESCRIPTION, version=settings.PROJECT_VERSION)
app.mount("/static", StaticFiles(directory="static"), name="static")

create_tables()
# executor = ThreadPoolExecutor()
register_app(app)
register_router(app)
register_cors(app)
register_middleware(app)
register_exception(app)

if __name__ == '__main__':
    uvicorn.run(app='main:app', reload=True, host="0.0.0.0", port=8866)
    # uvicorn.run(app='main:app', workers=10, reload=False, debug=False, host="0.0.0.0", port=8887)
