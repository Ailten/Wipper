from fastapi import FastAPI, Request, Response
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

# fastapi instance.
app = FastAPI()

# folder for views.
template = Jinja2Templates(directory='src/views')

# set folder public.
app.mount('/public', StaticFiles(directory='src/public'), name='public')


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
