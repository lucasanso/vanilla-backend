class User:
    def __init__(self, name: str, age: int, cpf: str):
        if not isinstance(name, str):
            raise TypeError("O nome deve ser uma string.")
        if not name.strip():
            raise ValueError("O nome não pode ficar em branco.")

        if type(age) is not int:
            raise TypeError("A idade deve ser um inteiro.")

        if not isinstance(cpf, str):
            raise TypeError("O CPF deve ser uma string.")
        
        self.name = name
        self.age = age
        self.cpf = cpf
        
    @property
    def get_name(self):
        return self.name
    
    @property
    def get_age(self):
        return self.age
    
    @property
    def get_cpf(self):
        return self.cpf