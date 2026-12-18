from fastapi import APIRouter
from .service import UserService
from .model import User

router = APIRouter(tags=["Iteradores do banco"])

@router.post('/register')
def register_users(name, age, cpf):
    user = User(name, age, cpf)
    
    return UserService.cadastra_usuario(user) 