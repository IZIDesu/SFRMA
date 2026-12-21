 ##########################################################################################################
###########################################################################################################
##           Notas Importantes
##\033[2J → → limpa o terminal equivalente ao comando "cls" ou "clear"
##\033[H → código de escape ANSI → coloca o cursor para a primeira linha do terminal
## • podes mandar o cursor para qualquer linha e coluna usando \033[L;CH (onde L é a linha e C é a coluna).
## • não existe linha 0 nem coluna 0 no padrão ANSI, começa em 1
###########################################################################################################
 ##########################################################################################################


class Main:
    def __init__(self, acoes, skip=False, running=True):
        self.acoes = acoes
        self.running = running
        self.gestorFrota = gestorFrota.GestorFrota()

        if skip:
            self.gestorFrota.carregar_datasets(1,1)
        
        #Lista das funções gerais
        self.lista_funções = [None,self.gestorFrota.carregar_datasets, 
                         self.gestorFrota.listar_robos, 
                         self.gestorFrota.consultar_robo, 
                         self.gestorFrota.listar_localizacoes, 
                         self.gestorFrota.criar_tarefa, 
                         self.gestorFrota.listar_tarefas, 
                         self.gestorFrota.atribuir_tarefa_robo, 
                         self.gestorFrota.executar_tarefa, 
                         self.gestorFrota.carregar_bateria_robo, 
                         self.gestorFrota.consultar_estado_frota, 
                         self.gestorFrota.editar_tarefa, 
                         self.gestorFrota.apagar_tarefa,
                         self.gestorFrota.guardar]
        while self.running:
            acao = is_valid_number(menu(), acoes[0])
            if acao == 0:
                self.running = False
                continue
            elif acao < 0:
                continue
            else:
                self.lista_funções[int(acao)](is_valid_number(menu(acao), self.acoes[acao]),acao)



#O código executado começa aqui!
import gestorDados
import gestorFrota
import localização
import meta
import robo
import tarefas
from ferramentas import *

import argparse

parser = argparse.ArgumentParser(description="Robotfleet")
parser.add_argument("-s", "--skip", default=False, action="store_true", help="Enable skip output")  # Boolean flag
args = parser.parse_args()

Main(acoes, args.skip) #Onde a simulação começa