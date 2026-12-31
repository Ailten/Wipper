from pydantic import BaseModel, field_validator
import re
from src.dto.user.user import User
from src.util.Crypt import Crypt

class UserDTOCreateAccount(BaseModel):
    email: str
    password: str

    # ------> validator.

    @field_validator('email')
    @classmethod
    def validate_email(cls, value: str) -> str:

        if not isinstance(value, str):
            raise TypeError()
        
        if re.search(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+.[a-zA-Z]{2,}$', value) == None:
            raise ValueError('Invalid parameter format')

        if len(value) > 100:
            raise ValueError('Invalid parameter format : need to be under 100 characters')
        
        return value
        
        
    @field_validator('password')
    @classmethod
    def validate_password(cls, value: str) -> str:

        if not isinstance(value, str):
            raise TypeError()
        
        is_has_lower_alpha = re.search(r'[a-z]', value) != None
        is_has_upper_alpha = re.search(r'[A-Z]', value) != None
        is_has_num = re.search(r'[0-9]', value) != None
        is_has_spe = re.search(r'[^0-9a-zA-Z]', value) != None
        if not is_has_lower_alpha:
            raise ValueError('Invalid parameter format : need lower alphabetic')
        if not is_has_upper_alpha:
            raise ValueError('Invalid parameter format : need upper alphabetic')
        if not is_has_num:
            raise ValueError('Invalid parameter format : need number')
        if not is_has_spe:
            raise ValueError('Invalid parameter format : need special char')

        return value
    
    # ------> cast.

    def toUser(self) -> User:
        """
        cast DTO into model.
        """
        return User(
            email=self.email,
            password=Crypt.hashStr(self.password)
        )