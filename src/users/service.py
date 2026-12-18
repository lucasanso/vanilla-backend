from .repository import UserRepository

class UserService:
    @staticmethod
    def cadastra_usuario(data: User):
        return UserRepository.persiste_usuario(data)
    