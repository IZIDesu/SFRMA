class Robo:
    def __init__(self, id, modelo, bateria, localizacao, estado):
        self.id = id
        self.modelo = modelo
        try:
            self.bateria = float(bateria)
        except ValueError:
            self.bateria = bateria
        self.localizacao = localizacao
        self.estado = estado

    def __str__(self):
        return f"{self.id},{self.modelo},{self.bateria},{self.localizacao},{self.estado}"

    def ilustrar_info(self, id=False, modelo=False, bateria=False, localizacao=False, estado=False, all=True):
        if not all:
            to_return = ""
            if id:
                to_return += self.id + ","
            if modelo:
                to_return += self.modelo + ","
            if bateria:
                to_return += str(self.bateria) + ","
            if localizacao:
                to_return += self.localizacao + ","
            if estado:
                to_return += self.estado + ","
            return to_return
        else:
            return f"{self.id},{self.modelo},{self.bateria},{self.localizacao},{self.estado}"
        
    def carregar_bateria(self):
        self.bateria = 100.0
        self.estado = "disponivel"

    def consumir_bateria(self, distancia):
        consumo = float(distancia) * 0.2
        self.bateria = max(0.0, self.bateria - consumo)

    def alterar_localizacao(self, localizacao):
        self.localizacao = localizacao

    def esta_disponivel(self):
        if isinstance(self.bateria, (int, float)):
            return self.estado == "disponivel" and self.bateria >= 25
        return False


# 測試用（確認無誤後刪除）
r1 = Robo("R001", "LIMO", "20", "BASE", "disponivel")
print("電量20%時可用嗎？", r1.esta_disponivel())  # 應該印出 False
r1.carregar_bateria()
print("充電後：", r1)  # 應該印出 R001,LIMO,100.0,BASE,disponivel