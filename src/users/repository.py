from sqlite3 import connect
from .model import User
from fastapi.responses import FileResponse

class UserRepository:
    @staticmethod
    def persiste_usuario(user: User):
        with connect('db/database.db') as conn:
            conn = conn.cursor()
            conn.execute('INSERT INTO t_pessoa(nome_pessoa, idade_pessoa, cpf_pessoa, id_type_pessoa) VALUES(?, ?, ?, ?);', (user.get_name, user.get_age, user.get_cpf, 1))
        
        return FileResponse("src/templates/index.html")
