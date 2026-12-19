class Robo:
    def __init__(self, id, modelo, bateria, localizacao, estado):
        self.id = id
        self.modelo = modelo
        self.bateria = bateria
        self.localizacao = localizacao
        self.estado = estado

    def __str__(self):
        return f"{self.id},{self.modelo},{self.bateria},{self.localizacao},{self.estado}"

    def ilustrar_info(self, id=False, modelo=False, bateria=False, localizacao=False, estado=False, all=True):
        if not all:
            to_return=""
            if id:
                to_return+=self.id+","
            if modelo:
                to_return+=self.modelo+","
            if bateria:
                to_return+=self.bateria+","
            if localizacao:
                to_return+=self.localizacao+","
            if estado:
                to_return+=self.estado+","
            return to_return
        else:
            return f"{self.id},{self.modelo},{self.bateria},{self.localizacao},{self.estado}"
        
    
    def carregar_bateria(self):
        self.bateria = 100

    def alterar_localizacao(self,localizacao):
        self.localizacao = localizacao

    def esta_disponivel(self):
        #if estado == "disponivel": #antes: "estado" sem self não existe e dava NameError
        if self.estado == "disponivel":
            return(True)
        else:
            return(False)