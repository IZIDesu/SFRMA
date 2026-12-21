        #Criar tarefa: A plataforma deve permitir criar uma nova tarefa a realizar por um robô.
         #• Identificador único
         #• Descrição
         #• Localização de origem
         #• Localização de destino
         #• Prioridade (baixa, média ou alta)
         #• Estado (inicialmente pendente)
         #• Robô atribuído (inicialmente vazio, se ainda não tiver sido feita atribuição)
            #regras:
         #• A origem e o destino devem corresponder a localizações existentes.
         #• O identificador da tarefa não pode estar repetido.
         #• A prioridade deve ser validada.

class Tarefa:
    def __init__(self, id, descricao, origem, destino, prioridade, estado, robo_atribuido):
        self.id = id
        self.descricao = descricao
        self.origem = origem
        self.destino = destino
        self.prioridade = prioridade
        self.estado = estado
        self.robo_atribuido = robo_atribuido

    def __str__(self): #com o __str__ posso fazer print qualquer class Tarefa, e vai mostrar o print a baixo
        return f"{self.id},{self.descricao},{self.origem},{self.destino},{self.prioridade},{self.estado},{self.robo_atribuido}"

    def ilustrar_info(self, id=False, modelo=False, bateria=False, localizacao=False, estado=False, all=True):
        if not all:
            to_return = ""
            if id:
                to_return += self.id + ","
            if descricao:
                to_return += self.descricao + ","
            if origem:
                to_return += self.origem + ","
            if destino:
                to_return += self.destino + ","
            if prioridade:
                to_return += self.prioridade + ","
            if estado:
                to_return += self.estado + ","
            if robo_atribuido:
                to_return += self.robo_atribuido + ","
            return to_return
        else:
            return f"{self.id},{self.descricao},{self.origem},{self.destino},{self.prioridade},{self.estado},{self.robo_atribuido}"
