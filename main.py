import os
import uvicorn
from fastapi import FastAPI, BackgroundTasks
from concurrent.futures import ThreadPoolExecutor
from fastapi.staticfiles import StaticFiles
from core import settings
from register.cors import register_cors
from register.exception import register_exception
from register.middleware import register_middleware
from register.app import register_app
from register.router import register_router
from db.database import init_db

# system.path.append(str(Path(__file__).absolute().parent.parent))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
app = FastAPI(title=settings.PROJECT_TITLE, description=settings.PROJECT_DESCRIPTION, version=settings.PROJECT_VERSION)
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount(f"{settings.API_STR}/avatar", StaticFiles(directory=settings.AVATAE_PATH), name="statics")
app.mount(f"{settings.API_STR}/global", StaticFiles(directory=settings.LOGO_PATH), name="statics")
app.mount(f"{settings.API_STR}/tools", StaticFiles(directory=settings.TOOL_PATH), name="statics")
# executor = ThreadPoolExecutor()
register_app(app)
register_router(app)
register_cors(app)
register_middleware(app)
register_exception(app)
init_db(app)


@app.on_event("startup")
async def startup_event():
    # 在这里编写您的代码，例如连接到数据库或其他服务。
    global_var = "hello world"
    # app.background_tasks = BackgroundTasks()
    print('start....')
    return False


if __name__ == '__main__':
    uvicorn.run(app='main:app', workers=1, reload=True, host="0.0.0.0", port=8866)
    # uvicorn.run(app='main:app', workers=10, reload=False, debug=False, host="0.0.0.0", port=8887)
