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


                                        #############################################
                                        ####### Pertencem á Lista de funções ########
                                        #############################################

    #menu do dataset: A plataforma deve permitir carregar os dados a partir dos ficheiros CSV fornecidos no Moodle: robots.csv, locations.csv e tasks.csv
     #O ficheiro de tarefas poderá conter tarefas iniciais e deverá incluir, no mínimo: identificador, descrição, origem, destino, prioridade e estado.
    def carregar_datasets(self, escolha, acao, input_action=True): #1

        if escolha == 0:
            None
        elif escolha == 1:
            #print(self.dir_robos)
            try:
                f_robos = open(self.dir_robos,"r") #f_ → ficheiro
                f_tarefas = open(self.dir_tarefas,"r")
                f_local = open(self.dir_local,"r")
            except:
                input("Ficheiro não encontrado\n(Pressione ENTER para continuar)")
                lista_caminhos = [self.dir_robos, self.dir_tarefas, self.dir_local]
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
            if input_action:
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
                    aguardar_input("Datasets não estão carregados!")
                    self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1)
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
                robo_consultar = menu(no_menu=True,input_on_text="Introduza o id do robô:\n")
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
                #if self.lista_tarefas:
                menu(acao, input_on=False,title="Lista de Tarefas Existentes",list_acoes=None)
                ultimo_id_tarefa=self.listar_tarefas(1,acao,rtn_ultimo_id_tarefa=True)
                #print("ultimo_id_tarefa",ultimo_id_tarefa)
                    #print("=============== Lista de Tarefas Existentes ===============")
                    #ultimo_id_tarefa = "T000"
                    #for tarefa in self.lista_tarefas:
                    #    #print(tarefa)
                    #    #tarefa_curtada = tarefa.split(",")
                    #    #if escolha == 2: #verifica se o argumento "escolha" é 2
                    #    pos_alinhamento_lista = [10,25,15,15,15,15,15]
                    #    robo_counter = 0
                    #    for item in tarefa[:5]:
                    #        #print(item)
                    #        print(f"{item:<{pos_alinhamento_lista[robo_counter]}}",end="")
                    #        if robo_counter == 0:
                    #            ultimo_id_tarefa = item
                    #        robo_counter += 1
                    #    print()
                #aguardar_input()
                nova_tarefa = []
                lista_perguntas = ["a descrição?\n","a origem?\n","o destino?\n","a perioridade?\n"]
                try:
                    novo_id_tarefa = f"T{int(ultimo_id_tarefa[1:])+1:03d}" #":03d" → isto fáz com que o texto fique com 3 caracteres e se não existir acrescenta um zero (ex: 1 → 001)
                    print(f"O id da nova tarefa é {novo_id_tarefa}")
                    nova_tarefa.append(novo_id_tarefa)
                    for i in range(4):
                        nova_tarefa.append(input(f"Qual é {lista_perguntas[i]}"))
                    nova_tarefa.extend(["pendente"," "])
                    self.lista_tarefas.append(nova_tarefa)
                except Exception as e:
                    pass
                #    #print(e)
                #    aguardar_input("Datasets não estão carregados!")
                #    self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1)
                #    #continue
                #nova_tarefa.append("")
                #print(self.lista_tarefas)
                #while True:
                #    list_acoes=["Sair","Que tarefa queres atribuir? (inserir ID ou apenas o número)","A qual robo?"]
                #    opcao = is_valid_number(menu(False,title="",list_acoes=list_acoes),list_acoes)
                #    if opcao == 0:
                #        print("Break")
                #        break
                #    if opcao == 1:
                #        id_tarefa = menu()

                #Tarefa(menu(acao))
                


            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

    #Listar tarefas: A plataforma deve permitir apresentar todas as tarefas existentes
     #• Apresentar identificador, descrição, origem, destino, prioridade, estado e robô atribuído.
     #• Permitir distinguir tarefas pendentes, atribuídas, em execução, concluídas e canceladas.
    def listar_tarefas(self, escolha, acao, repeticao=True, rtn_ultimo_id_tarefa=False):
        #self.carregar_datasets(1, None, input_action=False)
        while repeticao:
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            
            elif escolha > 0: #Verifica se o argumento "escolha" é 1
                print(escolha)
                if self.lista_tarefas:
                    ultimo_id_tarefa = "T000"
                    for tarefa in self.lista_tarefas:
                        if not (escolha==1 or "id" in tarefa or
                                escolha==2 and "pendente" in tarefa or 
                                escolha==3 and "atribuida" in tarefa or 
                                escolha==4 and "em_execucao" in tarefa or 
                                escolha==5 and "cancelada" in tarefa or
                                escolha==6 and "concluida" in tarefa):
                                continue
                        #print(tarefa)
                        #tarefa_curtada = tarefa.split(",")
                        #if escolha == 2: #verifica se o argumento "escolha" é 2
                        pos_alinhamento_lista = [10,25,15,15,15,15,15]
                        robo_counter = 0
                        for item in tarefa:
                            #print(item)
                            print(f"{item:<{pos_alinhamento_lista[robo_counter]}}",end="")
                            if robo_counter == 0 and rtn_ultimo_id_tarefa:
                                ultimo_id_tarefa = item
                            robo_counter += 1
                        print()
                    if rtn_ultimo_id_tarefa:
                        return ultimo_id_tarefa
                    
                    aguardar_input()
                
                else:
                    aguardar_input("Datasets não estão carregados!")
                    self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1)
                #print(self.lista_tarefas)
                #Tarefa(menu(acao))
                

            if repeticao:
                if acao != 6: #previne que quando é atualizado o dataset não fique preso a esta função
                    repeticao = False
                    continue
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
            
            if escolha == 1:
                ultimo_id_tarefa = self.listar_tarefas(escolha=2,acao=acao,rtn_ultimo_id_tarefa=True)
                id_tarefa = input("introduza o id da tarefa:\n")
                pesquisa = self.consultar_robo(escolha=1,acao=None,impressao=False,get_consulta=True)
                if pesquisa[0]:  #o robô foi encontrado
                    print(pesquisa[0]) 
                else:  #o robô não foi encontrado
                    print("Não?") 
                #id_robo = 
                #nova_tarefa = []
                #lista_perguntas = ["a descrição?\n","a origem?\n","o destino?\n","a perioridade?\n"]
                ##try:
                #novo_id_tarefa = f"T{int(ultimo_id_tarefa[1:])+1:03d}" #":03d" → isto fáz com que o texto fique com 3 caracteres e se não existir acrescenta um zero (ex: 1 → 001)
                #print(f"O id da nova tarefa é {novo_id_tarefa}")
                #nova_tarefa.append(novo_id_tarefa)
                #for i in range(4):
                #    nova_tarefa.append(input(f"Qual é {lista_perguntas[i]}"))
                #nova_tarefa.extend(["pendente"," "])
                #self.lista_tarefas.append(nova_tarefa)
#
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
            elif escolha == 1:
                if self.lista_robos:
                    id_robo = input("Introduza o ID do robô a carregar: ").strip()
                    robo_encontrado = False
                    for robo in self.lista_robos:
                        if "id" in robo.id.lower(): # 跳過 CSV 第一行的標題
                            continue
                        if robo.id.lower() == id_robo.lower():
                            robo_encontrado = True
                            if robo.bateria >= 100:
                                print(f"O robô {robo.id} já tem a bateria a 100%!")
                            else:
                                robo.estado = "carregamento" # 充電中的狀態更新 (RF11)
                                print(f"A carregar o robô {robo.id}...")
                                robo.carregar_bateria() # 呼叫你在 robo.py 寫的方法，把電量變 100% 並設為 disponivel
                                print(f"O robô {robo.id} foi carregado com sucesso! Bateria: {robo.bateria}% | Estado: {robo.estado}")
                            break
                    if not robo_encontrado:
                        print(f"O robô com o ID '{id_robo}' não foi encontrado!")
                    aguardar_input()
                else:
                    aguardar_input("Datasets não estão carregados!")
                    self.carregar_datasets(is_valid_number(menu(1), acoes[1]), 1)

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
            
            if escolha == 1:
                if self.lista_tarefas:
                    id_remove = input("Introduza o id da tarefa a remover: \n")
                    tarefa_encontrada = False
                    for tarefa in self.lista_tarefas:
                        if id_remove in tarefa:
                            self.lista_tarefas.remove(tarefa)
                            print(f"A tarefa {tarefa} foi apagada com sucesso!")
                            tarefa_encontrada = True
                    if not tarefa:
                        print(f"A tarefa com o id {id_remove} não foi encontrada!")
                else:
                    aguardar_input("Datasets não estão carregados!")
                    self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1)




            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])


    def guardar(self, escolha, acao, repeticao=True):
        while repeticao:
            if escolha == 0:
                repeticao = False
            
            if escolha == 1:
                None
            
            if repeticao:
                escolha = is_valid_number(menu(acao),acoes[acao])
