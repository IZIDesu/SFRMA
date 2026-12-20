from ferramentas import*
from robo import*
from tarefas import*
from localização import* #classe Localizacao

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
    def carregar_datasets(self, escolha, acao, input_action=True, return_escolha=False): #1
        
        if escolha == 0:
            if return_escolha:
                return escolha
            pass
        elif escolha == 1:
            #print(self.dir_robos)
            try:
                f_robos = open(self.dir_robos,"r") #f_ → ficheiro
                f_tarefas = open(self.dir_tarefas,"r",encoding="utf-8")
                f_local = open(self.dir_local,"r")
            except:
                input("Ficheiro não encontrado\n(Pressione ENTER para continuar)")
                lista_caminhos = [self.dir_robos, self.dir_tarefas, self.dir_local]
                repeticao = False
                return

            local = f_local.readlines()
            header = True
            self.lista_robos.clear() #evita robôs repetidos (e com o estado antigo) se carregares duas vezes
            for linha_robo in f_robos:
                linha_curtada = linha_robo.strip().split(",")
                if "id" in linha_curtada[0]:
                    linha_curtada[0] = "id"
                if "localizacao" in linha_curtada[3]:
                    linha_curtada[3] = local[0][3:].strip()
                for location in local:
                    if not header:
                        if linha_curtada[3] in location:    
                            linha_curtada[3] = location.strip()
                            break
                self.lista_robos.append(Robo(*linha_curtada)) #O asterisco faz com que cada elemento da lista fique como um argumento separado!
                header = False

            self.lista_tarefas.clear() #evita tarefas repetidas se carregares duas vezes
            for linha in f_tarefas:
                linha_curtada = linha.strip().split(",")
                if "id" in linha_curtada[0]:
                    linha_curtada[0] = "id"
                if linha_curtada[0] == "id" or len(linha_curtada) != 7: #salta o cabeçalho e linhas incompletas
                    continue
                #self.lista_tarefas.append(linha_curtada)
                self.lista_tarefas.append(Tarefa(*linha_curtada)) #cada tarefa passa a ser um objeto Tarefa

            self.lista_localizacoes.clear()
            #for linha in f_local: #o ficheiro já foi lido até ao fim pelo readlines()
            for linha in local[1:]: #local[1:] salta o cabeçalho
                linha_curtada = linha.strip().split(",")
                if len(linha_curtada) != 3: #salta linhas vazias ou incompletas
                    continue
                #self.lista_localizacoes.append(linha_curtada)
                self.lista_localizacoes.append(Localizacao(*linha_curtada))


            
            f_robos.close()
            f_tarefas.close()
            f_local.close()
            if input_action:
                print("Ficheiros carregados com sucesso!")
                aguardar_input()
            if return_escolha:
                return escolha


    #menu da listagem dos robôs
     #• Apresentar, pelo menos, identificador, modelo, bateria, localização e estado.
     #• A listagem deverá ser ordenada pelo identificador do robô.
    def listar_robos(self, escolha, acao, repeticao=True): 
        
        while repeticao: #entra em loop se o argumento/(variavel local) for "True"
            pos_alinhamento_lista=[7,15,10,10,30,20,0]
            if not self.lista_robos and escolha > 0:
                aguardar_input("Datasets não estão carregados!")
                teste = self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True)
                print(teste)
                if self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True) == 0:
                    continue
                
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
                continue
            #try:
            elif escolha > 0:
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
                        continue
                    
                    elif not (escolha == 1 or "modelo" in robo.ilustrar_info() or escolha == 3 and "disponivel" in robo.ilustrar_info() and not "indisponivel" in robo.ilustrar_info() or escolha == 4 and "indisponivel" in robo.ilustrar_info() or escolha == 5 and "ocupado" in robo.ilustrar_info() or escolha == 6 and "carregamento" in robo.ilustrar_info()):
                        continue
                    else:
                        #print(robo.ilustrar_info())
                        robo_counter = 0
                        for item in robo_curtado:
                            robo_counter += 1 #incrementa 1 ao contador
                            #apenas para formatar a tabela como deve de ser
                            print(f"{item:<{pos_alinhamento_lista[robo_counter-1]}}",end="")
                        print()
                
                aguardar_input()

            terminal_func(True, True) #Limpa o terminal e coloca o cursor na primeira linha
            if repeticao: #verifica se o argumento "repeticao" é "True"
                escolha = is_valid_number(menu(acao), acoes[acao]) #ulustra o menu e pede ao utilizador uma ação

    #menu da consulta dos robôs
     #• Pesquisar o robô pelo identificador.
     #• Informar o utilizador caso o robô não exista.
    def consultar_robo(self, escolha, acao, impressao=True, repeticao=True, get_pos=False, get_consulta=False): #3
        while repeticao: #entra em loop se o argumento/(variavel local) for "True" 
            if not self.lista_robos and escolha and not (get_consulta or get_pos) > 0:
                aguardar_input("Datasets não estão carregados!")
                if self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True) == 0:
                    continue

            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            elif escolha == 1: #Verifica se o argumento "escolha" é 1
                to_return = []
                robo_consultar = menu(no_menu=True,input_on_text="Introduza o id do robô:\n(Introduza \"sair\" para sair)\n")
                if robo_consultar.lower() == "sair":
                    break
                existe=False
                for linha in self.lista_robos:
                    robo_curtado = linha.ilustrar_info().split(",")
                    if robo_consultar in robo_curtado[0]:
                        to_return.append(True)
                        if impressao:
                            print(f"{robo_consultar}, existe!")
                            aguardar_input()
                        if get_pos:
                            to_return.append(f"{robo_curtado[0]} em {robo_curtado[3]}")
                            if get_consulta:
                                to_return.append(robo_consultar)
                            #return f"{robo_curtado[0]} em {robo_curtado[3]}"
                        if get_consulta:
                            to_return.append(robo_consultar)
                        return(to_return)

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
            if not self.lista_robos and escolha > 0:
                aguardar_input("Datasets não estão carregados!")
                if self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True) == 0:
                    continue

            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
                continue
            elif escolha == 1:
                for robo in self.lista_robos:
                    robo_curtado = robo.ilustrar_info().split(",")
                    print(f"{robo_curtado[0]} em {robo_curtado[3]}") #imprime a informação do robôs + localização
            elif escolha == 2:
                pesquisa = self.consultar_robo(escolha=1,acao=None,impressao=False,get_pos=True,get_consulta=True)
                print(pesquisa)
                if pesquisa[0]: 
                    print(pesquisa[1])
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
            if not self.lista_robos and escolha > 0:
                aguardar_input("Datasets não estão carregados!")
                if self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True) == 0:
                    continue

            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
                continue

            elif escolha == 1: #Verifica se o argumento "escolha" é 1
                #if self.lista_tarefas:
                menu(acao, input_on=False,title="Lista de Tarefas Existentes",list_acoes=None)
                ultimo_id_tarefa=self.listar_tarefas(1,acao,rtn_ultimo_id_tarefa=True)
                nova_tarefa = []
                lista_perguntas = ["o id","a descrição","a origem","o destino",f"a perioridade"]
                try:
                    novo_id_tarefa = f"T{int(ultimo_id_tarefa[1:])+1:03d}" #":03d" → isto fáz com que o texto fique com 3 caracteres e se não existir acrescenta um zero (ex: 1 → 001)
                    print(f"O id da nova tarefa é {novo_id_tarefa}")
                    nova_tarefa.append(novo_id_tarefa)
                    for i in range(4):
                        for p in range(i+1):
                            print(f"{lista_perguntas[p][2:]}: {nova_tarefa[p]}",end="\t")
                        print()
                        notCorrect = True
                        while notCorrect:
                            if i == 3:
                                prioridade_escolhida = input(f"Qual é {lista_perguntas[i+1]} ({lista_prioridades[0]}/ {lista_prioridades[1]}/ {lista_prioridades[2]})?\n").lower()
                                for prioridade in lista_prioridades:
                                    if prioridade_escolhida == prioridade:
                                        nova_tarefa.append(prioridade_escolhida)
                                        notCorrect = False
                                if notCorrect:
                                    aguardar_input(f"A prioridade {prioridade_escolhida} é invalida!")
                            else:
                                nova_tarefa.append(input(f"Qual é {lista_perguntas[i+1]}?\n"))
                                notCorrect = False
                            terminal_func(True,True)
                    nova_tarefa.extend(["pendente"," "])
                    self.lista_tarefas.append(nova_tarefa)
                    print("Tarefa Criada:",end="\n\t")                                       #Print para ficar bonito
                    for i in range(len(lista_perguntas)):                                    #  *
                        print(f"{lista_perguntas[i][2:]:<15}: {nova_tarefa[i]}",end="\n\t")  #  *
                    print()                                                                  #  *
                    aguardar_input("")
                except Exception as e:
                    pass

            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

    #Listar tarefas: A plataforma deve permitir apresentar todas as tarefas existentes
     #• Apresentar identificador, descrição, origem, destino, prioridade, estado e robô atribuído.
     #• Permitir distinguir tarefas pendentes, atribuídas, em execução, concluídas e canceladas.
    def listar_tarefas(self, escolha, acao, repeticao=True, rtn_ultimo_id_tarefa=False):
        while repeticao:
            if not self.lista_tarefas and escolha > 0:
                aguardar_input("Datasets não estão carregados!")
                if self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True) == 0:
                    continue

            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            
            elif escolha > 0: #Verifica se o argumento "escolha" é 1
                ultimo_id_tarefa = "T000"
                for tarefa in self.lista_tarefas:
                    print(self.lista_tarefas)
                    print(":::::",tarefa)
                    if not (escolha==1 or "id" in tarefa or
                            escolha==2 and "pendente" in tarefa or 
                            escolha==3 and "atribuida" in tarefa or 
                            escolha==4 and "em_execucao" in tarefa or 
                            escolha==5 and "cancelada" in tarefa or
                            escolha==6 and "concluida" in tarefa):
                            continue
                    pos_alinhamento_lista = [10,25,15,15,15,15,15]
                    robo_counter = 0
                    for item in tarefa:
                        print(f"{item:<{pos_alinhamento_lista[robo_counter]}}",end="")
                        if robo_counter == 0 and rtn_ultimo_id_tarefa:
                            ultimo_id_tarefa = item
                        robo_counter += 1
                    print()
                if rtn_ultimo_id_tarefa:
                    return ultimo_id_tarefa
                
                aguardar_input()
                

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
            if not self.lista_tarefas and not self.lista_robos and escolha > 0:#caso os datasets não estejam carregados
                aguardar_input("Datasets não estão carregados!")
                if self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True) == 0:
                    continue

            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            
            if escolha == 1:
                ultimo_id_tarefa = self.listar_tarefas(escolha=2,acao=acao,rtn_ultimo_id_tarefa=True)
                not_correct = True
                robo_id = None
                tarefa_counter = 0
                sair_mode = False
                #self.consultar_tarefa()
                while not_correct and not sair_mode:
                    id_tarefa = input("introduza o id da tarefa:\n(Introduza \"sair\" para sair)\n")
                    if id_tarefa.lower() == "sair":
                        sair_mode = True
                        break 
                    for tarefa in self.lista_tarefas:
                        if id_tarefa == tarefa[0]:
                            not_correct = False
                            break
                        tarefa_counter +=1
                
                    if not_correct:
                        #print(self.lista_tarefas)
                        aguardar_input(f"{id_tarefa} não é uma tarefa valida")
                
                not_correct = True
                while not_correct and not sair_mode:
                    pesquisa = self.consultar_robo(escolha=1,acao=None,impressao=False,get_consulta=True,get_pos=True)
                    if pesquisa[0]:  #o robô foi encontrado
                        robo_id = pesquisa[1]
                        not_correct = False
                    else:  #o robô não foi encontrado
                        aguardar_input(f"{pesquisa[1]} não é um robo valido")
                if not sair_mode:
                    self.lista_tarefas[tarefa_counter][5] = "atribuida"
                    self.lista_tarefas[tarefa_counter][6] = robo_id
                    print(self.lista_tarefas[tarefa_counter])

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
            if not self.lista_tarefas and escolha > 0:
                aguardar_input("Datasets não estão carregados!")
                if self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True) == 0:
                    continue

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
            if not self.lista_tarefas and escolha > 0:
                aguardar_input("Datasets não estão carregados!")
                if self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True) == 0:
                    continue

            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop

            if escolha == 1:
                total_robos = 0
                total_tarefas = 0
                soma_baterias = 0

                # Cada sublista tem: [estado_no_csv, texto_a_imprimir, contador]
                robos_por_estado = [
                    ["disponivel", "Disponíveis:", 0],
                    ["ocupado", "Ocupados:", 0],
                    ["carregamento", "Em carregamento:", 0],
                    ["indisponivel", "Indisponíveis:", 0]
                ]

                tarefas_por_estado = [
                    ["pendente", "Pendentes:", 0],
                    ["atribuida", "Atribuídas:", 0],
                    ["em_execucao", "Em execução:", 0],
                    ["concluida", "Concluídas:", 0],
                    ["cancelada", "Canceladas:", 0]
                ]

                for robo in self.lista_robos:
                    if robo.id == "id":
                        continue
                    total_robos += 1
                    soma_baterias += int(robo.bateria)
                    for item in robos_por_estado:
                        if robo.estado == item[0]:
                            item[2] += 1
                try:
                    bateria_media = soma_baterias / total_robos
                except:
                    aguardar_input("Tenta novamente!")
                    continue
                for tarefa in self.lista_tarefas:
                    if tarefa.id == "id":
                        continue
                    total_tarefas += 1
                    for item in tarefas_por_estado:
                        if tarefa.estado == item[0]:
                            item[2] += 1

                titulos = ["Estado da frota", "Estado das tarefas"]
                totais_texto = [f"Total de robôs: {total_robos:>4}", f"Total de tarefas: {total_tarefas}"]
                listas_estados = [robos_por_estado, tarefas_por_estado]

                for i in range(2):
                    print(f"=============== {titulos[i]} ===============")
                    print(totais_texto[i])
                    for _, rotulo, quantidade in listas_estados[i]:
                        print(f"  {rotulo:<17} {quantidade}")
                    if i == 0:
                        print(f"Bateria média da frota: {bateria_media:.1f}%\n")
                
                aguardar_input()

            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

    #Editar tarefa: A plataforma deve permitir alterar uma tarefa existente.
     #• Pesquisar a tarefa pelo seu identificador.
     #• Permitir alterar descrição, origem, destino e prioridade.
     #• Não permitir alterações incoerentes com o estado da tarefa, por exemplo alterar uma tarefa já concluída.
    def editar_tarefa(self, escolha, acao, repeticao=True):
        while repeticao:
            if not self.lista_tarefas and escolha > 0:
                aguardar_input("Datasets não estão carregados!")
                if self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True) == 0:
                    continue

            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop

            if escolha == 1:
                self.listar_tarefas(escolha=2,acao=acao,rtn_ultimo_id_tarefa=True)
            
            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

    #Apagar tarefa: A plataforma deve permitir remover uma tarefa existente.
     #• Pesquisar a tarefa pelo seu identificador.
     #• Apenas tarefas pendentes ou canceladas poderão ser removidas.
     #• Após a remoção, apresentar confirmação ao utilizador.
    def apagar_tarefa(self, escolha, acao, repeticao=True):
        while repeticao:
            if not self.lista_tarefas and escolha > 0:
                aguardar_input("Datasets não estão carregados!")
                if self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True) == 0:
                    continue

            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            
            if escolha == 1:
                id_remove = input("Introduza o id da tarefa a remover: \n")
                tarefa_encontrada = False
                for tarefa in self.lista_tarefas:
                    if id_remove in tarefa:
                        self.lista_tarefas.remove(tarefa)
                        print(f"A tarefa {tarefa} foi apagada com sucesso!")
                        tarefa_encontrada = True
                if not tarefa:
                    print(f"A tarefa com o id {id_remove} não foi encontrada!")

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
                





    #Funções adicionais
    def consultar_tarefa(self, running=True, tarefa_counter=False):
        to_return = []
        while running and not sair_mode:
            id_tarefa = input("introduza o id da tarefa:\n(Introduza \"sair\" para sair)\n")
            if id_tarefa.lower() == "sair":
                sair_mode = True
                break 
            for tarefa in self.lista_tarefas:
                if id_tarefa == tarefa[0]:
                    not_correct = False
                    break
                if tarefa_counter:
                    tarefa_counter +=1

            if running:
                aguardar_input(f"{id_tarefa} não é uma tarefa valida")

        return()
