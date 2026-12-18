from typing import Annotated
from fastapi import APIRouter, Form
from .service import UserService
from .model import User

router = APIRouter(tags=["Iteradores do banco"])

@router.post('/register')
def register_users(name: Annotated[str, Form()], age: Annotated[int, Form()], cpf: Annotated[str, Form()]):
    try:
        user = User(name, age, cpf)
        
        return UserService.cadastra_usuario(user) 
        
    except Exception as e:
        return {'error': f'Ocorreu um erro: {e}', 'status_code': 400}
    