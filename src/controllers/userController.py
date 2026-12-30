from fastapi import APIRouter, Request, Form
from fastapi.templating import Jinja2Templates
from src.dto.user.userDtoCreateAccount import UserDTOCreateAccount

user_router = APIRouter(prefix='/user', tags=['User'])
template = Jinja2Templates(directory='src/views')


@user_router.get('/createAccount')
def createAccount(request: Request):
    """
    web page form create acount.
    """
    return template.TemplateResponse(name='userCreateAccount.html', request=request)


@user_router.post('/createAccount')
async def creatAccount(
    request: Request,
    user_dto_create_account: UserDTOCreateAccount
):
    """
    end-point to send package for action of create account user.
    """

    user = user_dto_create_account.toUser()

    # check if email is already on DB User.
    # insert User.

    # connect User into session nav.
    
    return { 'success': True }