from ferramentas import*
from robo import*
from tarefas import*

class GestorFrota:
    def __init__(self):
        self.robos = []
        self.lista_robos = []
        self.dir_robos = "data/robots.csv"
        self.lista_tarefas = []
        self.dir_tarefas = "data/tasks.csv"
        self.lista_localizacoes = []
        self.dir_local = "data/locations.csv"


                                            ############################################
                                            ###### Pertencem á Lista de funções ########
                                            ############################################

    #menu do dataset: A plataforma deve permitir carregar os dados a partir dos ficheiros CSV fornecidos no Moodle: robots.csv, locations.csv e tasks.csv
     #O ficheiro de tarefas poderá conter tarefas iniciais e deverá incluir, no mínimo: identificador, descrição, origem, destino, prioridade e estado.
    def carregar_datasets(self, escolha, acao): #1

        if escolha == 0:
            None
        elif escolha == 1:
            #print(self.dir_robos)
            try:
                f_robos = open(self.dir_robos,"r") #f → ficheiro
                f_tarefas = open(self.dir_tarefas,"r")
                f_local = open(self.dir_local,"r")
            except:
                input("Ficheiro não encontrado\n(Pressione ENTER para continuar)")
                repeticao = False
                return

            local = f_local.readlines()
            #print(cp_robos)
            header = True
            for linha_robo in f_robos:
                linha_curtada = linha_robo.strip().split(",")
                if "id" in linha_curtada[0]:
                    linha_curtada[0] = "id"
                if "localizacao" in linha_curtada[3]:
                    linha_curtada[3] = local[0][3:].strip()
                    #linha_curtada[3][0] = "codigo"
                    #print(linha_curtada)
                    #linha_curtada += local[1]
                    #linha_curtada += local[2]
                for location in local:
                    #print(location)
                    if not header:
                        if linha_curtada[3] in location:    
                            linha_curtada[3] = location.strip()
                            break
                self.lista_robos.append(Robo(*linha_curtada)) #O asterisco faz com que cada elemento da lista fique como um argumento separado!
                #print(f"{Robo(*linha_curtada)}")
                header = False
                #self.lista_robos.append(linha_curtada)

            for linha in f_tarefas:
                linha_curtada = linha.strip().split(",")
                if "id" in linha_curtada[0]:
                    linha_curtada[0] = "id"
                self.lista_tarefas.append(linha_curtada)

            for linha in f_local:
                linha_curtada = linha.strip().split(",")
                self.lista_localizacoes.append(linha_curtada)

            
            f_robos.close()
            f_tarefas.close()
            f_local.close()
            print("Ficheiros carregados com sucesso!")
            aguardar_input()



            #if escolha == 0: #Verifica se o argumento "escolha" é 0
            #    repeticao = False #mete a variavel repeticao como falso, parando o loop
            #if repeticao:
            #    escolha = is_valid_number(menu(acao), acoes[acao])


    #menu da listagem dos robôs
     #• Apresentar, pelo menos, identificador, modelo, bateria, localização e estado.
     #• A listagem deverá ser ordenada pelo identificador do robô.
    def listar_robos(self, escolha, acao, repeticao=True): 
        
        while repeticao: #entra em loop se o argumento/(variavel local) for "True"
            #print(f"{escolha} é {type(escolha)}")
            pos_alinhamento_lista=[7,15,10,10,30,20,0]
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
                continue
            #try:
            elif escolha > 0:
                if self.lista_robos:
                    for robo in self.lista_robos:
                        robo_curtado = robo.ilustrar_info().split(",")
                        if escolha == 2: #verifica se o argumento "escolha" é 2
                            pos_alinhamento_lista = [7,10,10,30,20,0,0]
                            info = robo.ilustrar_info(id=True, bateria=True, localizacao=True, estado=True,all=False)
                            list_info = info.split(",")
                            robo_counter = 0
                            for item in list_info:
                                print(f"{item:<{pos_alinhamento_lista[robo_counter]}}",end="")
                                robo_counter += 1
                            print()
                            #print(robo.ilustrar_info(id=True, bateria=True, localizacao=True, estado=True)) #imprime a informação do robôs + bateria + localização + estado
                            continue
                        

                        elif not (escolha == 1 or "modelo" in robo.ilustrar_info() or escolha == 3 and "disponivel" in robo.ilustrar_info() and not "indisponivel" in robo.ilustrar_info() or escolha == 4 and "indisponivel" in robo.ilustrar_info() or escolha == 5 and "ocupado" in robo.ilustrar_info() or escolha == 6 and "carregamento" in robo.ilustrar_info()):
                            continue
                        else:
                            #print(robo.ilustrar_info())
                            robo_counter = 0
                            for item in robo_curtado:
                                #print(f"item: {item}",end="\t")
                                robo_counter += 1 #incrementa 1 ao contador
                            #apenas para formatar a tabela como deve de ser
                                #if item in ["LIMO","modelo"] or robo_counter==3 or (robo_counter==5 and item == "nome") or (robo_counter==6 and item == "distancia_base"): 
                                    
                                    #print(robo_counter)
                                #    print(f"{item:<{pos_alinhamento_lista[robo_counter-1]}}",end="")
                                #else:
                                #    print(f"{item:<{pos_alinhamento_lista[robo_counter-1]}}",end="")
                                #    #print(item,end="\t") #imprime a informação do robô
                                print(f"{item:<{pos_alinhamento_lista[robo_counter-1]}}",end="")
                            print()
                    
                    aguardar_input()
                else:
                    aguardar_input(entrada=self.lista_robos,lista=True)
            #except Exception as e:
            #    aguardar_input(entrada=e,lista=True)

            terminal_func(True, True) #Limpa o terminal e coloca o cursor na primeira linha
            if repeticao: #verifica se o argumento "repeticao" é "True"
                escolha = is_valid_number(menu(acao), acoes[acao]) #ulustra o menu e pede ao utilizador uma ação

    #menu da consulta dos robôs
     #• Pesquisar o robô pelo identificador.
     #• Informar o utilizador caso o robô não exista.
    def consultar_robo(self, escolha, acao, impressao=True, repeticao=True, get_pos=False, get_consulta=False): #3
        while repeticao: #entra em loop se o argumento/(variavel local) for "True" 
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            elif escolha == 1: #Verifica se o argumento "escolha" é 1
                robo_consultar = menu(no_menu=True)
                #print(f"Pesquisa: {robo_consultar}\nlista_robos: {self.lista_robos}")
                existe=False
                for linha in self.lista_robos:
                    robo_curtado = linha.ilustrar_info().split(",")
                    if robo_consultar in robo_curtado[0]:
                        if impressao:
                            #print(linha)
                            print(f"{robo_consultar}, existe!")
                            aguardar_input()
                        if get_pos:
                            if get_consulta:
                                return [f"{robo_curtado[0]} em {robo_curtado[3]}",robo_consultar]
                            return f"{robo_curtado[0]} em {robo_curtado[3]}"
                        if get_consulta:
                            return [True,robo_consultar]
                        return(True)

                if impressao:
                    print(f"{robo_consultar}, não existe!")
                    aguardar_input()
                if get_consulta:
                    return [False, robo_consultar]
                return(False)

            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

    #Listar localizacoes
     #• Apresentar código, nome e distância/valor de referência associado.
     #• Ordenar a listagem alfabeticamente pelo nome ou pelo código.
    def listar_localizacoes(self, escolha, acao, repeticao=True): #4
        while repeticao:
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
                continue
            elif escolha == 1:
                for robo in self.lista_robos:
                    robo_curtado = robo.ilustrar_info().split(",")
                    print(f"{robo_curtado[0]} em {robo_curtado[3]}") #imprime a informação do robôs + localização
            elif escolha == 2:
                #robo_escolha = menu(no_menu=True)
                pesquisa = self.consultar_robo(escolha=1,acao=None,impressao=False,get_pos=True,get_consulta=True)
                if pesquisa[0]: 
                    print(pesquisa[0])
                else:
                    aguardar_input(pesquisa[1],valor=True)
                    if repeticao:
                        escolha = is_valid_number(menu(acao), acoes[acao])
                        continue
                    

            aguardar_input()

            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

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
    def criar_tarefa(self, escolha, acao, repeticao=True):
        while repeticao:
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
                continue

            elif escolha == 1: #Verifica se o argumento "escolha" é 1
                if self.lista_tarefas:
                    for tarefa in self.lista_tarefas:
                        #print(tarefa)
                        #tarefa_curtada = tarefa.split(",")
                        #if escolha == 2: #verifica se o argumento "escolha" é 2
                        pos_alinhamento_lista = [10,25,15,15,15,15,15]
                        robo_counter = 0
                        for item in tarefa[:2]:
                            #print(item)
                            print(f"{item:<{pos_alinhamento_lista[robo_counter]}}",end="")
                            robo_counter += 1
                        print()
                #print(self.lista_tarefas)
                while True:
                    opcao = menu(1,title="",list_acoes=["Sair","Que tarefa queres atribuir? (inserir ID ou apenas o número)","A qual robo?"])
                    if opcao == 0:
                        break
                    if opcao == 1:
                        id_tarefa = menu()

                #Tarefa(menu(acao))
                


            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

    #Listar tarefas: A plataforma deve permitir apresentar todas as tarefas existentes
     #• Apresentar identificador, descrição, origem, destino, prioridade, estado e robô atribuído.
     #• Permitir distinguir tarefas pendentes, atribuídas, em execução, concluídas e canceladas.
    def listar_tarefas(escolha, acao, repeticao=True):
        while repeticao:
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            
            elif escolha == 1: #Verifica se o argumento "escolha" é 1
                if self.lista_tarefas:
                    for tarefa in self.lista_tarefas:
                        #print(tarefa)
                        #tarefa_curtada = tarefa.split(",")
                        #if escolha == 2: #verifica se o argumento "escolha" é 2
                        pos_alinhamento_lista = [10,25,15,15,15,15,15]
                        robo_counter = 0
                        for item in tarefa:
                            #print(item)
                            print(f"{item:<{pos_alinhamento_lista[robo_counter]}}",end="")
                            robo_counter += 1
                        print()
                #print(self.lista_tarefas)
                #Tarefa(menu(acao))

            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])
                

    #Atribuir tarefa a um robo: A plataforma deve permitir atribuir uma tarefa pendente a um robô.
     #• O robô deve existir e estar disponível.
     #• O robô deve possuir um nível de bateria igual ou superior a 25%.
     #• A tarefa deve encontrar-se no estado pendente.
     #• Após a atribuição, a tarefa passa ao estado atribuída e o robô passa ao estado ocupado.
    def atribuir_tarefa_robo(self, escolha, acao, repeticao=True):
        while repeticao:
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

    #Executar tarefa: A plataforma deve simular a execução de uma tarefa previamente atribuída a um robô.
     #• A tarefa deve estar atribuída a um robô válido.
     #• A execução deve calcular um consumo de bateria com base numa regra: Exemplo: 𝑐𝑜𝑛𝑠𝑢𝑚𝑜 = 𝑑𝑖𝑠𝑡â𝑛𝑐𝑖𝑎 ∗ 0.2
     #Nota: bateria não pode ficar abaixo de 0%
     #• No final da execução, a localização do robô deve passar a corresponder ao destino da
     #tarefa.
     #• A tarefa deve passar ao estado concluída e o robô deve regressar ao estado disponível.
    def executar_tarefa(self, escolha, acao, repeticao=True):
        while repeticao:
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

    #Carregar bateria de um robo: A plataforma deve permitir simular o carregamento da bateria de um robô.
     #• O robô deve existir.
     #• O carregamento deve atualizar o nível de bateria para 100%.
     #• O estado do robô deve ser atualizado de forma coerente durante e após o carregamento.
    def carregar_bateria_robo(self, escolha, acao, repeticao=True):
        while repeticao:
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            if escolha==1:
                print("em construção")
            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

    #Consultar estado da frota: A plataforma deve apresentar um resumo do estado da frota e das tarefas
     #• Apresentar o número total de robôs.
     #• Apresentar quantos robôs se encontram disponíveis, ocupados, em carregamento e indisponíveis.
     #• Calcular e apresentar a bateria média da frota.
    def consultar_estado_frota(self, escolha, acao, repeticao=True):
        while repeticao:
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

    #Editar tarefa: A plataforma deve permitir alterar uma tarefa existente.
     #• Pesquisar a tarefa pelo seu identificador.
     #• Permitir alterar descrição, origem, destino e prioridade.
     #• Não permitir alterações incoerentes com o estado da tarefa, por exemplo alterar uma tarefa já concluída.
    def editar_tarefa(self, escolha, acao, repeticao=True):
        while repeticao:
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

    #Apagar tarefa: A plataforma deve permitir remover uma tarefa existente.
     #• Pesquisar a tarefa pelo seu identificador.
     #• Apenas tarefas pendentes ou canceladas poderão ser removidas.
     #• Após a remoção, apresentar confirmação ao utilizador.
    def apagar_tarefa(self, escolha, acao, repeticao=True):
        while repeticao:
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])
