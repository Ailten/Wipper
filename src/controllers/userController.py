from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

user_router = APIRouter(prefix='/user', tags=['User'])
template = Jinja2Templates(directory='src/views')


@user_router.get('/createAcount')
def createAcount(request: Request):
    """
    web page form create acount.
    """
    return template.TemplateResponse(name='userCreateAcount.html', request=request)