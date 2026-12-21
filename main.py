from fastapi import FastAPI, Request, Response, APIRouter
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import src.controllers as controllers

# fastapi instance.
app = FastAPI()

# folder for views.
template = Jinja2Templates(directory='src/views')

# set folder public.
app.mount('/public', StaticFiles(directory='src/public'), name='public')

# include all route controller.
for item_controller in dir(controllers):
    item = getattr(controllers, item_controller)
    if isinstance(item, APIRouter):
        app.include_router(item)


@app.get("/")
def home(request: Request):
    """
    home page.
    """
    return template.TemplateResponse(name='index.html', request=request)


@app.head("/")
def index_head():
    """
    endpoint to confirm default url is valide (when call as head).
    """
    return Response(status_code=200)
