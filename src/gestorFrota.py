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
                if len(linha_curtada) != 7: #salta o cabeçalho e linhas incompletas #linha_curtada[0] == "id"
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
                    
                    elif not (escolha == 1 or "modelo" in robo.ilustrar_info() or (escolha == 3 and "disponivel" in robo.ilustrar_info() and not "indisponivel" in robo.ilustrar_info()) or escolha == 4 and "indisponivel" in robo.ilustrar_info() or escolha == 5 and "ocupado" in robo.ilustrar_info() or escolha == 6 and "carregamento" in robo.ilustrar_info()):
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
    def consultar_robo(self, escolha, acao, impressao=True, repeticao=True, get_pos=False, get_consulta=False, get_robo=False, robo_id=False): #3
        while repeticao: #entra em loop se o argumento/(variavel local) for "True" 
            if not self.lista_robos and escolha and not (get_consulta or get_pos) > 0:
                aguardar_input("Datasets não estão carregados!")
                if self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True) == 0:
                    continue

            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop
            elif escolha == 1: #Verifica se o argumento "escolha" é 1
                to_return = []
                if robo_id:
                    robo_consultar = robo_id
                else:
                    robo_consultar = menu(no_menu=True,input_on_text="Introduza o id do robô:\n(Introduza \"sair\" para sair)\n").upper()
                if robo_consultar == "SAIR":
                    break
                existe=False
                for linha in self.lista_robos:
                    robo_curtado = linha.ilustrar_info().split(",")
                    if robo_consultar.upper() == robo_curtado[0]:
                        to_return.append(True)
                        if impressao:
                            print(f"{robo_consultar}, existe!")
                            aguardar_input()
                        if get_pos:
                            to_return.append(f"{robo_curtado[0]} em {robo_curtado[3]}")
                            if get_consulta:
                                to_return.append(robo_consultar)
                        if get_consulta:
                            to_return.append(robo_consultar)
                        if get_robo:
                            to_return.append(linha)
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
                                for prioridade in range(len(lista_prioridades)):
                                    if prioridade_escolhida == lista_prioridades[prioridade] or prioridade_escolhida == str(prioridade+1):
                                        nova_tarefa.append(lista_prioridades[prioridade])
                                        notCorrect = False
                                if notCorrect:
                                    aguardar_input(f"A prioridade {prioridade_escolhida} é invalida!")
                            else:
                                if i == 1 or i == 2:
                                    print("Localizações existentes:")
                                    for localizacao in self.lista_localizacoes:
                                        print(f"  {localizacao.codigo:<8}{localizacao.nome}")
                                    print()
                                nova_tarefa.append(input(f"Qual é {lista_perguntas[i+1]}?\n").upper())
                                
                                notCorrect = False
                            terminal_func(True,True)
                    nova_tarefa.extend(["pendente",""])
                    self.lista_tarefas.append(Tarefa(*nova_tarefa)) #O asterisco (*) desempacota os 7 elementos da lista nova_tarefa pela ordem exata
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
                    if not (escolha==1 or "id" == tarefa.estado or
                            escolha==2 and "pendente" == tarefa.estado or 
                            escolha==3 and "atribuida" == tarefa.estado or 
                            escolha==4 and "em_execucao" == tarefa.estado or 
                            escolha==5 and "cancelada" == tarefa.estado or
                            escolha==6 and "concluida" == tarefa.estado):
                            continue
                    pos_alinhamento_lista = [10,25,15,15,15,15,15]
                    atributos = str(tarefa).split(",") # transforma "T001,Transportar..." numa lista!
                    for i, item in enumerate(atributos):
                        print(f"{item:<{pos_alinhamento_lista[i]}}", end="")
                    print()
                if rtn_ultimo_id_tarefa:
                    ultimo_id_tarefa = tarefa.id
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
                ultimo_id_tarefa = self.lista_tarefas[-1].id
                not_correct = True
                robo_id = None
                #tarefa_selecionada = None
                #sair_mode = False
                sair_mode, tarefa_selecionada = self.consultar_tarefa(acao) #Consulta a tarefa e retorna a tarefa e um switch

                not_correct = True
                while not_correct and not sair_mode:
                    #mostra só os robôs que podem receber a tarefa
                    aptos = []
                    for robo in self.lista_robos:
                        if robo.esta_disponivel() and int(robo.bateria) >= 25:
                            aptos.append(robo)
                    if not aptos:
                        print("Não há nenhum robô disponível com pelo menos 25% de bateria.")
                        return
                    menu(None,input_on=False,title="Robôs disponíveis",list_acoes=None)
                    print("(com bateria superior ou igual a 25%)")
                    for robo in aptos:
                        print(f"  {robo.id:<6}{robo.modelo:<15}{robo.bateria}%")
                    print()
                    pesquisa = self.consultar_robo(escolha=1,acao=None,impressao=False,get_consulta=True,get_robo=True)
                    # |-pesquisa[0] → bool
                    # |-pesquisa[1] → id
                    # |-pesquisa[2] → objeto do robo
                    if pesquisa[0] and int(pesquisa[2].bateria) >= 25 and not (pesquisa[2].estado == "ocupado"):  #o robô foi encontrado
                        robo_id = pesquisa[1]
                        not_correct = False
                    else:  #o robô não foi encontrado
                        try:
                            aguardar_input(f"{pesquisa[1]} que está {pesquisa[2].estado} não é um robo valido")
                        except:#caso não exista robô
                            aguardar_input(f"{pesquisa[1]} não é um robo valido")
                        

                if not sair_mode:
                    tarefa_selecionada.estado = "atribuida"
                    tarefa_selecionada.robo_atribuido = robo_id
                    pesquisa[2].estado = "ocupado"

                    aguardar_input(f"Tarefa {tarefa_selecionada.id} atribuída ao robô {pesquisa[2].id}")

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

            if escolha == 1:
                #só as tarefas que têm um robô e ainda não terminaram
                executaveis = []
                for tarefa in self.lista_tarefas:
                    if tarefa.estado == "atribuida" or tarefa.estado == "em_execucao":
                        executaveis.append(tarefa)
                if not executaveis:
                    print("Não há tarefas atribuídas para executar.")
                    return
                print("Tarefas que podem ser executadas:")
                print(f"  {"id tarefa":<10}{"estado":^13}{"origem":<8}  →  {"destino":<8}\t{"id Robô":<8} % de bateria")
                for tarefa in executaveis:
                    pesquisa = self.consultar_robo(escolha=1,acao=None,impressao=False,get_robo=True,robo_id=tarefa.robo_atribuido)
                    robo = pesquisa[1]
                    bateria = f"{robo.bateria}%" if robo is not None else "-" #"-" se o robô não existir
                    print(f"  {tarefa.id:^10}{tarefa.estado:<13}{tarefa.origem:^8}  →  {tarefa.destino:^8}\t{tarefa.robo_atribuido:^8} {bateria}")

                while True:
                    id_tarefa = input("introduza o id da tarefa:\n(Introduza \"sair\" para sair)\n").upper()
                    if not id_tarefa: #para prevenir que a função "consultar_tarefa" pense que para premitir o texto
                        continue
                    if id_tarefa == "0" or id_tarefa == "SAIR":
                        return
                    tarefa = self.consultar_tarefa(acao, rtn_switch=False, rtn_tarefa=True, id_tarefa=id_tarefa, mostrar_lista=False, pesquisar_atribuida=False) #Consulta a tarefa e retorna a tarefa e um switch
                    
                    if tarefa is None:
                        print(f"Não existe nenhuma tarefa com o ID '{id_tarefa}'.")
                        continue #volta a pedir o ID
                    if tarefa not in executaveis:
                        print(f"A tarefa {tarefa.id} está {tarefa.estado}: só podem ser executadas tarefas atribuídas ou em execução.")
                        continue
                    try:
                        robo = self.procurar_robo(tarefa.robo_atribuido)
                    except:
                        pass
                    if robo is None:
                        print(f"A tarefa {tarefa.id} não está atribuída a um robô válido.")
                        continue
                    
                    origem = None
                    destino = None
                    for localizacao in self.lista_localizacoes:
                        if localizacao.codigo == tarefa.origem:
                            origem = localizacao
                        if localizacao.codigo == tarefa.destino:
                            destino = localizacao
                        if origem and destino: # Pára o ciclo logo que encontrar ambos
                            break
                    
                    if origem is None or destino is None:
                        print(f"A origem ou o destino da tarefa {tarefa.id} não existe.")
                        continue
                    break

                #consumo = distância * 0.2, em que a distância é a diferença entre os valores de referência
                distancia = abs(int(destino.distancia_base) - int(origem.distancia_base)) #calcula o modulo dos dois valores
                consumo = distancia * 0.2
                bateria_antes = int(robo.bateria)
                bateria_depois = max(0, int(round(bateria_antes - consumo, 2))) #int arredonda para baixo; o max não deixa descer de 0

                estado_antes = tarefa.estado
                tarefa.estado = "concluida"

                print(f"Tarefa {tarefa.id} executada pelo robô {robo.id}.")
                if animation_mode:
                    passos = 1000 #precisão da animação/ quanto maior mais tempo vai demorar 

                    for p in range(passos + 1):
                        for _ in range(animation_tick):#a variavel animation_tick serve para ajustar a velocidade
                            pass
                        
                        progresso = p / passos  # Vai de 0.0 (início) até 1.0 (fim)
                        dist_atual = distancia * progresso
                        bat_atual = bateria_antes - (bateria_antes - bateria_depois) * progresso

                         # Calcula quantas bolinhas e quantos traços mostrar
                        largura_barra = 10
                        cheios = int(largura_barra * progresso)
                        vazios = largura_barra - cheios
                        barra = "•" * cheios + "-" * vazios

                        print(f"Distância percorrida: {dist_atual:.2f}/{distancia:.2f} | Bateria: {bat_atual:.2f}% | {origem.codigo} [{barra}] {destino.codigo}", end="\r")

                    print()  # Garante que o próximo print no terminal não escreve por cima da linha


                else:
                    print(f"Distância: {distancia} ({origem.codigo} -> {destino.codigo}) | Consumo: {consumo:.1f}%")
                    print(f"Bateria: {bateria_antes}% -> {robo.bateria}% | Localização: {destino.codigo}")
                    print(f"Estado da tarefa: {tarefa.estado} | Estado do robô: {robo.estado}")

                robo.bateria = str(bateria_depois) #texto, como quando é lido do ficheiro
                robo.alterar_localizacao(f"{destino.codigo},{destino.nome},{destino.distancia_base}") #mesmo formato do carregamento
                robo.estado = "disponivel"
                aguardar_input()
            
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
                                bateria_antiga = robo.bateria #apenas utilizado para fazer a animação
                                robo.estado = "carregamento" # 充電中的狀態更新 (RF11)
                                print(f"A carregar o robô {robo.id}...")
                                robo.carregar_bateria() # 呼叫你在 robo.py 寫的方法，把電量變 100% 並設為 disponivel
                                if animation_mode:
                                    passos = 1000 #precisão da animação/ quanto maior mais tempo vai demorar 
                                    for p in range(passos + 1):
                                        for _ in range(animation_tick):#a variavel animation_tick serve para ajustar a velocidade
                                            pass
                                        progresso = p / passos  # Vai de 0.0 (início) até 1.0 (fim)
                                        bateria_atual = bateria_antiga + (100-bateria_antiga) * progresso
                                        # Calcula quantas bolinhas e quantos traços mostrar
                                        largura_barra = 10
                                        cheios = int(largura_barra * progresso)
                                        vazios = largura_barra - cheios
                                        barra = "█" * cheios + "-" * vazios

                                        print(f"Bateria: [{barra}]{bateria_atual:.2f}%", end="\r")
                                    print()


                                else:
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
                #repete o pedido do ID até ser indicada uma tarefa que possa ser editada
                not_correct = True
                def ilustar_tarefa(tarefa):
                    pos_alinhamento_lista = [10,25,15,15,15,15,15]
                    ilustar = str(tarefa).split(",")
                    info = tarefa.ilustrar_info(all=True)
                    list_info = info.split(",")
                    titulo = self.lista_tarefas[0].ilustrar_info(all=True).split(",")
                    ilustar_list = [titulo, list_info]
                    for lista in ilustar_list:
                        robo_counter = 0
                        for item in lista:
                            print(f"{item:<{pos_alinhamento_lista[robo_counter]}}",end="")
                            robo_counter += 1
                        print()

                #Pede um código até corresponder a uma localização existente (ou "0" para cancelar)
                def pedir_localizacao(texto, atual=""):
                    while True:
                        terminal_func(cls=True,cursor_mv=True)
                        ilustar_tarefa(tarefa)
                        print("Localizações disponíveis: (Enter para manter)")
                        for localizacao in self.lista_localizacoes:
                            print(f"  {localizacao.codigo:<8}{localizacao.nome}")

                        codigo = input(f"{texto}: ").strip().upper() or atual #Enter mantém o valor atual
                        existe_localizacao = False 
                        for localizacao in self.lista_localizacoes:
                            if localizacao.codigo == codigo and codigo != "":
                                existe_localizacao = localizacao
                                break
                        if codigo == "0" or existe_localizacao:
                            return codigo
                        print(f"A localização '{codigo}' não existe. Tenta outra vez.")
                        
                while not_correct:
                    id_tarefa = input("introduza o id da tarefa:\n(Introduza \"sair\" para sair)\n").upper()
                    if not id_tarefa: #para prevenir que a função "consultar_tarefa" pense que para premitir o texto
                        continue
                    if id_tarefa == "0" or id_tarefa == "SAIR":
                        return
                    tarefa = self.consultar_tarefa(acao, rtn_switch=False, rtn_tarefa=True, id_tarefa=id_tarefa, mostrar_lista=False, pesquisar_atribuida=False) #Consulta a tarefa e retorna a tarefa e um switch
                    #repete o pedido do ID até ser indicada uma tarefa que possa ser editada
                    if tarefa is None:
                        print(f"Não existe nenhuma tarefa com o ID '{id_tarefa}'.")
                        continue #volta a pedir o ID

                    ilustar_tarefa(tarefa)
                    #tarefas terminadas não podem ser alteradas
                    if tarefa.estado == "concluida" or tarefa.estado == "cancelada":
                        print(f"A tarefa está {tarefa.estado} e não pode ser alterada.")
                        terminal_func(cls=True,cursor_mv=True)
                        continue #volta a pedir o ID
                    terminal_func(cls=True,cursor_mv=True)
                    break #tarefa válida: sai do ciclo e começa a edição
                
                print("Enter mantém o valor atual; 0 cancela sem alterar nada.")
                while True:
                    terminal_func(cls=True,cursor_mv=True)
                    ilustar_tarefa(tarefa)
                    descricao = input(f"Descrição [{tarefa.descricao}]: ").strip() or tarefa.descricao
                    print(f"descricao: {descricao}")
                    if descricao == "0":
                        return
                    if "," not in descricao and descricao:
                        tarefa.descricao = descricao
                        break
                    print("A descrição não pode ter vírgulas, porque separam as colunas do CSV.")

                origem = tarefa.origem
                destino = tarefa.destino
                if tarefa.estado == "pendente":
                    origem = pedir_localizacao(f"Código da origem [{tarefa.origem}]", tarefa.origem)
                    if origem == "0":
                        return
                    tarefa.origem = origem

                    destino = pedir_localizacao(f"Código do destino [{tarefa.destino}]", tarefa.destino)
                    if destino == "0":
                        return
                    tarefa.destino = destino
                else: #atribuida ou em_execucao: o robô já conta com este percurso
                    print("A tarefa já tem um robô atribuído: a origem e o destino não podem mudar.")

                while True:
                    terminal_func(cls=True,cursor_mv=True)
                    ilustar_tarefa(tarefa)
                    prioridade = input(f"Prioridade (baixa/media/alta) [{tarefa.prioridade}]: ").strip().lower().replace("é", "e") or tarefa.prioridade
                    if prioridade == "0":
                        return
                    if prioridade in ["baixa", "media", "alta"]:
                        tarefa.prioridade = prioridade
                        break
                    print("Prioridade inválida. Escreve baixa, media ou alta.")
                #só aqui é que a tarefa muda, depois de todos os valores estarem validados
                
                terminal_func(cls=True,cursor_mv=True)
                ilustar_tarefa(tarefa)
                aguardar_input(f"Tarefa editada com sucesso!")
                not_correct = False 
            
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
                self.listar_tarefas(escolha=1, acao=acao)
                id_remove = input("Introduza o id da tarefa a remover: \n").strip().upper()
                tarefa_encontrada = False

                for tarefa in self.lista_tarefas:
                    if id_remove == tarefa.id:  # Compara diretamente com o atributo .id
                        self.lista_tarefas.remove(tarefa)
                        print(f"A tarefa {tarefa.id} foi apagada com sucesso!")
                        tarefa_encontrada = True
                        break  # Pára o ciclo assim que encontra e apaga

                if not tarefa_encontrada:  # Verifica a flag booleana e não o objeto 'tarefa'
                    print(f"A tarefa com o id {id_remove} não foi encontrada!")

            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])


    def guardar(self, escolha, acao, repeticao=True):
        while repeticao:
            if escolha == 0:
                repeticao = False
            
            if escolha == 1:
                if not self.lista_tarefas:
                    aguardar_input("Datasets não estão carregados!")
                    if self.carregar_datasets(is_valid_number(menu(1),acoes[1]),1,return_escolha=True) == 0:
                        continue
                if not self.lista_tarefas and not self.lista_robos:
                    aguardar_input("Não existem dados carregados para guardar!")
                else:
                    # 1. Guardar o ficheiro de tarefas
                    with open(self.dir_tarefas, "w", encoding="utf-8") as f_tarefas:
                        f_tarefas.write("id,descricao,origem,destino,prioridade,estado,robo_atribuido\n")
                        for tarefa in self.lista_tarefas:
                            if tarefa.id == "id": # Segurança extra caso o cabeçalho esteja na lista
                                continue
                            f_tarefas.write(f"{tarefa}\n")
        
                    # 2. Guardar o ficheiro de robôs (caso tenhas alterado estados ou baterias)
                    with open(self.dir_robos, "w", encoding="utf-8") as f_robos:
                        f_robos.write("id,modelo,bateria,localizacao,estado\n")
                        for robo in self.lista_robos:
                            if robo.id == "id":
                                continue
                            campos = str(robo).split(",")
                            campos.pop(5) # Remove o 6º elemento (distancia á base)
                            campos.pop(4) # Remove o 5º elemento (full name localização)
                            f_robos.write(",".join(campos) + "\n")
        
                    aguardar_input("Alterações guardadas com sucesso nos ficheiros CSV!")
            
            if repeticao:
                escolha = is_valid_number(menu(acao),acoes[acao])
                





    #Funções adicionais
    def consultar_tarefa(self, acao, running=True, rtn_tarefa=True, rtn_switch=True, id_tarefa=False, mostrar_lista=True, modo_lista=2, pesquisar_atribuida=True):
        sair_mode = False
        tarefa_selecionada = None
        while running:
            if mostrar_lista:
                menu(None,input_on=False,title="Lista das tarefas pendentes",list_acoes=None)
                self.listar_tarefas(escolha=modo_lista,acao=acao,rtn_ultimo_id_tarefa=True) #modo_lista: 2 → mostra apenas os pendentes
            if id_tarefa:
                id_tarefa = id_tarefa
                
            else:
                id_tarefa = input("introduza o id da tarefa:\n(Introduza \"sair\" para sair)\n").upper()
                if id_tarefa.lower() == "sair":
                    sair_mode = True
                    running = False
                    continue

            for tarefa in self.lista_tarefas:
                if id_tarefa == tarefa.id:
                    tarefa_selecionada = tarefa # Guarda o objeto
                    if pesquisar_atribuida:
                        if tarefa.estado == "pendente": #verifica se existe a tarefa e está pendente
                            running = False
                            continue
                    else:
                        running = False
                        break

            if running and pesquisar_atribuida:
                try:
                    if tarefa_selecionada:
                        if tarefa_selecionada.estado == "atribuida":
                            aguardar_input(f"{id_tarefa} está {tarefa_selecionada.estado} ao {tarefa_selecionada.robo_atribuido}, não é uma tarefa valida")
                        else:
                            aguardar_input(f"{id_tarefa} está {tarefa_selecionada.estado} por {tarefa_selecionada.robo_atribuido}, não é uma tarefa valida")
                    else:
                        aguardar_input(f"{id_tarefa} não é uma tarefa valida")
                except:
                    aguardar_input(f"{id_tarefa} não é uma tarefa valida")
            
            elif running:
                # Só chega aqui com o running=True e pesquisar_atribuida=False, logo a tarefa não existe!
                if id_tarefa: # Se o ID foi passado por argumento, sai para não entrar em loop infinito
                    return None
                aguardar_input(f"{id_tarefa} não é uma tarefa valida")

        if mostrar_lista:
            aguardar_input(f"{id_tarefa} está {tarefa_selecionada.estado} e pronta para ser atribuida")
        if rtn_tarefa and rtn_switch:
            return(sair_mode,tarefa_selecionada)
        elif rtn_tarefa:
            return(tarefa_selecionada)
        elif rtn_switch:
            return(sair_mode)
