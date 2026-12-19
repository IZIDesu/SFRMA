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
                f_tarefas = open(self.dir_tarefas,"r",encoding="utf-8-sig")
                f_local = open(self.dir_local,"r")
            except:
                input("Ficheiro não encontrado\n(Pressione ENTER para continuar)")
                repeticao = False
                return

            local = f_local.readlines()
            #print(cp_robos)
            header = True
            self.lista_robos.clear() #evita robôs repetidos (e com o estado antigo) se carregares duas vezes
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
                    print(f"{'id':<10}{'descricao':<25}{'origem':<15}{'destino':<15}") #cabeçalho
                    for tarefa in self.lista_tarefas:
                        #print(tarefa)
                        #tarefa_curtada = tarefa.split(",")
                        #if escolha == 2: #verifica se o argumento "escolha" é 2
                        pos_alinhamento_lista = [10,25,15,15,15,15,15]
                        robo_counter = 0
                        #for item in tarefa[:4]:
                        for item in [tarefa.id, tarefa.descricao, tarefa.origem, tarefa.destino]:
                            #print(item)
                            print(f"{item:<{pos_alinhamento_lista[robo_counter]}}",end="")
                            robo_counter += 1
                        print()
                    aguardar_input()
                #print(self.lista_tarefas)
                #Ciclo antigo guardado para a atribuição (RF9): não tinha saída, porque menu() devolve texto e "0" != 0
                #while True:
                #    opcao = menu(acao,list_acoes=["Sair","Que tarefa queres atribuir? (inserir ID ou apenas o número)","A qual robo?"])
                #    if opcao == 0:
                #        break
                #    if opcao == 1:
                #        id_tarefa = menu()

                if self.lista_localizacoes: #sem localizações não há como validar a origem e o destino
                    if self.nova_tarefa():
                        print("Tarefa criada com sucesso.")
                    else:
                        print("Criação cancelada.")
                else:
                    print("Carrega primeiro os datasets (opção 1).")
                aguardar_input()

                #Tarefa(menu(acao))
                


            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])

    #Devolve a tarefa com esse ID, ou None se não existir
    def procurar_tarefa(self, id_tarefa):
        for tarefa in self.lista_tarefas:
            if tarefa.id == id_tarefa:
                return tarefa
        return None

    #Devolve a localização com esse código, ou None se não existir
    def procurar_localizacao(self, codigo):
        for localizacao in self.lista_localizacoes:
            if localizacao.codigo == codigo:
                return localizacao
        return None

    #Pede um código até corresponder a uma localização existente (ou "0" para cancelar)
    def pedir_localizacao(self, texto, atual=""):
        while True:
            codigo = input(f"{texto}: ").strip().upper() or atual #Enter mantém o valor atual
            if codigo == "0" or self.procurar_localizacao(codigo):
                return codigo
            print(f"A localização '{codigo}' não existe. Tenta outra vez.")

    #Acrescenta a tarefa como nova linha no fim do tasks.csv. Devolve True se conseguiu gravar
    def gravar_tarefa(self, tarefa):
        try:
            with open(self.dir_tarefas, "r", encoding="utf-8-sig") as ficheiro:
                conteudo = ficheiro.read()
            #"a" acrescenta no fim sem apagar nada; newline="\r\n" mantém o fim de linha do ficheiro original
            with open(self.dir_tarefas, "a", encoding="utf-8", newline="\r\n") as ficheiro:
                if conteudo and not conteudo.endswith("\n"):
                    ficheiro.write("\n") #evita colar a tarefa nova à última linha
                ficheiro.write(f"{tarefa.id},{tarefa.descricao},{tarefa.origem},{tarefa.destino},{tarefa.prioridade},{tarefa.estado},{tarefa.robo_atribuido}\n")
            return True
        except (OSError, UnicodeError):
            return False

    #Calcula o ID da próxima tarefa: o maior número que existe + 1 (ex.: T072 -> T073)
    def proximo_id(self):
        maior = 0
        for tarefa in self.lista_tarefas:
            numero = tarefa.id[1:] #tira o "T" e fica só o número
            if numero.isdecimal() and int(numero) > maior:
                maior = int(numero)
        return f"T{maior + 1:03d}" #03d completa com zeros até 3 algarismos

    #Pede os dados, valida-os e cria a tarefa. Devolve True se criou e False se o utilizador cancelou
    def nova_tarefa(self):
        print("=============== Nova tarefa (0 para cancelar) ===============")

        id_tarefa = self.proximo_id() #gerado automaticamente, por isso nunca se repete
        print(f"ID: {id_tarefa}")

        #Antes o ID era escrito pelo utilizador:
        #while True: #identificador: obrigatório e não repetido
        #    id_tarefa = input("ID: ").strip().upper()
        #    if id_tarefa == "0":
        #        return False
        #    if id_tarefa == "":
        #        print("O ID não pode estar vazio.")
        #    elif "," in id_tarefa:
        #        print("O ID não pode ter vírgulas.")
        #    elif self.procurar_tarefa(id_tarefa):
        #        print(f"Já existe uma tarefa com o ID {id_tarefa}.")
        #    else:
        #        break

        while True: #descrição: obrigatória
            descricao = input("Descrição: ").strip()
            if descricao == "0":
                return False
            if "," in descricao:
                print("A descrição não pode ter vírgulas, porque separam as colunas do CSV.")
            elif descricao != "":
                break
            else:
                print("A descrição não pode estar vazia.")

        self.mostrar_codigos()

        origem = self.pedir_localizacao("Código da origem")
        if origem == "0":
            return False
        destino = self.pedir_localizacao("Código do destino")
        if destino == "0":
            return False

        while True: #prioridade: só baixa, media ou alta
            prioridade = input("Prioridade (baixa/media/alta): ").strip().lower().replace("é", "e")
            if prioridade == "0":
                return False
            if prioridade in ["baixa", "media", "alta"]:
                break
            print("Prioridade inválida. Escreve baixa, media ou alta.")

        #estado inicial pendente e robô atribuído vazio
        nova = Tarefa(id_tarefa, descricao, origem, destino, prioridade, "pendente", "")
        self.lista_tarefas.append(nova)
        if self.gravar_tarefa(nova):
            print(f"Tarefa gravada em {self.dir_tarefas}.")
        else:
            print("Aviso: não foi possível gravar no ficheiro. A tarefa fica só em memória.")
        return True

    def mostrar_codigos(self):
        print("Localizações disponíveis:")
        for localizacao in self.lista_localizacoes:
            print(f"  {localizacao.codigo:<8}{localizacao.nome}")

    #Substitui no tasks.csv só a linha desta tarefa. Devolve True se conseguiu gravar
    def atualizar_tarefa_csv(self, tarefa):
        try:
            with open(self.dir_tarefas, "r", encoding="utf-8-sig") as ficheiro:
                linhas = ficheiro.readlines()
            for i in range(len(linhas)):
                if linhas[i].strip().split(",")[0] == tarefa.id:
                    linhas[i] = f"{tarefa.id},{tarefa.descricao},{tarefa.origem},{tarefa.destino},{tarefa.prioridade},{tarefa.estado},{tarefa.robo_atribuido}\n"
                    with open(self.dir_tarefas, "w", encoding="utf-8-sig", newline="\r\n") as ficheiro:
                        ficheiro.writelines(linhas) #as outras linhas são escritas tal como estavam
                    return True
            return False #a tarefa não está no ficheiro
        except (OSError, UnicodeError):
            return False

    #Pesquisa uma tarefa pelo ID e altera descrição, origem, destino e prioridade
    def alterar_tarefa(self):
        if not self.lista_tarefas:
            print("Carrega primeiro os datasets (opção 1).")
            return

        #repete o pedido do ID até ser indicada uma tarefa que possa ser editada
        while True:
            id_tarefa = input("ID da tarefa a editar (0 para cancelar): ").strip().upper()
            if id_tarefa == "0":
                return
            tarefa = self.procurar_tarefa(id_tarefa)
            if tarefa is None:
                print(f"Não existe nenhuma tarefa com o ID '{id_tarefa}'.")
                continue #volta a pedir o ID
            print(tarefa) #usa o __str__ da classe Tarefa

            #tarefas terminadas não podem ser alteradas
            if tarefa.estado == "concluida" or tarefa.estado == "cancelada":
                print(f"A tarefa está {tarefa.estado} e não pode ser alterada.")
                continue #volta a pedir o ID
            break #tarefa válida: sai do ciclo e começa a edição

        print("Enter mantém o valor atual; 0 cancela sem alterar nada.")
        while True:
            descricao = input(f"Descrição [{tarefa.descricao}]: ").strip() or tarefa.descricao
            if descricao == "0":
                return
            if "," not in descricao:
                break
            print("A descrição não pode ter vírgulas, porque separam as colunas do CSV.")

        origem = tarefa.origem
        destino = tarefa.destino
        if tarefa.estado == "pendente":
            self.mostrar_codigos()
            origem = self.pedir_localizacao(f"Código da origem [{tarefa.origem}]", tarefa.origem)
            if origem == "0":
                return
            destino = self.pedir_localizacao(f"Código do destino [{tarefa.destino}]", tarefa.destino)
            if destino == "0":
                return
        else: #atribuida ou em_execucao: o robô já conta com este percurso
            print("A tarefa já tem um robô atribuído: a origem e o destino não podem mudar.")

        while True:
            prioridade = input(f"Prioridade (baixa/media/alta) [{tarefa.prioridade}]: ").strip().lower().replace("é", "e") or tarefa.prioridade
            if prioridade == "0":
                return
            if prioridade in ["baixa", "media", "alta"]:
                break
            print("Prioridade inválida. Escreve baixa, media ou alta.")

        #só aqui é que a tarefa muda, depois de todos os valores estarem validados
        tarefa.descricao = descricao
        tarefa.origem = origem
        tarefa.destino = destino
        tarefa.prioridade = prioridade
        if self.atualizar_tarefa_csv(tarefa):
            print(f"Tarefa alterada e gravada em {self.dir_tarefas}.")
        else:
            print("Aviso: não foi possível gravar no ficheiro. A alteração fica só em memória.")

    #Retira do tasks.csv a linha desta tarefa. Devolve True se conseguiu gravar
    def remover_tarefa_csv(self, tarefa):
        try:
            with open(self.dir_tarefas, "r", encoding="utf-8-sig") as ficheiro:
                linhas = ficheiro.readlines()
            for i in range(len(linhas)):
                if linhas[i].strip().split(",")[0] == tarefa.id:
                    del linhas[i] #apaga só esta linha da lista
                    with open(self.dir_tarefas, "w", encoding="utf-8-sig", newline="\r\n") as ficheiro:
                        ficheiro.writelines(linhas)
                    return True
            return False #a tarefa não está no ficheiro
        except (OSError, UnicodeError):
            return False

    #Pesquisa uma tarefa pelo ID e remove-a, se estiver pendente ou cancelada
    def remover_tarefa(self):
        if not self.lista_tarefas:
            print("Carrega primeiro os datasets (opção 1).")
            return

        #repete o pedido do ID até ser indicada uma tarefa que possa ser removida
        while True:
            id_tarefa = input("ID da tarefa a remover (0 para cancelar): ").strip().upper()
            if id_tarefa == "0":
                return
            tarefa = self.procurar_tarefa(id_tarefa)
            if tarefa is None:
                print(f"Não existe nenhuma tarefa com o ID '{id_tarefa}'.")
                continue #volta a pedir o ID
            if tarefa.estado != "pendente" and tarefa.estado != "cancelada":
                print(f"A tarefa {tarefa.id} está {tarefa.estado}: só podem ser removidas tarefas pendentes ou canceladas.")
                continue #volta a pedir o ID
            break #tarefa válida: pode ser removida

        #só sai da lista em memória se também saiu do ficheiro
        if self.remover_tarefa_csv(tarefa):
            self.lista_tarefas.remove(tarefa)
            print(f"Tarefa {tarefa.id} ({tarefa.descricao}) removida com sucesso.")
        else:
            print(f"Não foi possível gravar no ficheiro. A tarefa {tarefa.id} não foi removida.")

    #Devolve o robô com esse ID, ou None se não existir
    def procurar_robo(self, id_robo):
        for robo in self.lista_robos:
            if robo.id == id_robo:
                return robo
        return None

    #Muda no robots.csv só o estado deste robô. Devolve True se conseguiu gravar
    def atualizar_estado_robo_csv(self, id_robo, estado, bateria=None, localizacao=None):
        try:
            with open(self.dir_robos, "r", encoding="utf-8-sig", newline="") as ficheiro:
                linhas = ficheiro.readlines()
            for i in range(len(linhas)):
                colunas = linhas[i].rstrip("\r\n").split(",")
                if colunas[0] == id_robo and len(colunas) == 5:
                    fim_de_linha = linhas[i][len(linhas[i].rstrip("\r\n")):] #mantém o fim de linha do ficheiro
                    colunas[4] = estado #a 5.ª coluna é o estado
                    if bateria is not None:
                        colunas[2] = str(bateria) #a 3.ª coluna é a bateria
                    if localizacao is not None:
                        colunas[3] = localizacao #a 4.ª coluna é o código da localização
                    linhas[i] = ",".join(colunas) + fim_de_linha
                    with open(self.dir_robos, "w", encoding="utf-8-sig", newline="") as ficheiro:
                        ficheiro.writelines(linhas)
                    return True
            return False #o robô não está no ficheiro
        except (OSError, UnicodeError):
            return False

    #Atribui uma tarefa pendente a um robô disponível e com bateria suficiente
    def atribuir_tarefa(self):
        if not self.lista_tarefas or not self.lista_robos:
            print("Carrega primeiro os datasets (opção 1).")
            return

        #a tarefa tem de existir e estar pendente
        while True:
            id_tarefa = input("ID da tarefa a atribuir (0 para cancelar): ").strip().upper()
            if id_tarefa == "0":
                return
            tarefa = self.procurar_tarefa(id_tarefa)
            if tarefa is None:
                print(f"Não existe nenhuma tarefa com o ID '{id_tarefa}'.")
                continue #volta a pedir o ID da tarefa
            if tarefa.estado != "pendente":
                print(f"A tarefa {tarefa.id} está {tarefa.estado}: só podem ser atribuídas tarefas pendentes.")
                continue
            break
        print(tarefa)

        #mostra só os robôs que podem receber a tarefa
        aptos = []
        for robo in self.lista_robos:
            if robo.esta_disponivel() and int(robo.bateria) >= 25:
                aptos.append(robo)
        if not aptos:
            print("Não há nenhum robô disponível com pelo menos 25% de bateria.")
            return
        print("Robôs disponíveis com 25% de bateria ou mais:")
        for robo in aptos:
            print(f"  {robo.id:<6}{robo.modelo:<15}{robo.bateria}%")

        #o robô tem de existir, estar disponível e ter pelo menos 25% de bateria
        while True:
            id_robo = input("ID do robô (0 para cancelar): ").strip().upper()
            if id_robo == "0":
                return
            robo = self.procurar_robo(id_robo)
            if robo is None:
                print(f"Não existe nenhum robô com o ID '{id_robo}'.")
                continue #volta a pedir o ID do robô
            if not robo.esta_disponivel():
                print(f"O robô {robo.id} não está disponível (estado: {robo.estado}).")
                continue
            if int(robo.bateria) < 25:
                print(f"O robô {robo.id} tem {robo.bateria}% de bateria: são precisos pelo menos 25%.")
                continue
            break

        #grava primeiro o robô; se a tarefa falhar, repõe o robô para os dois ficheiros baterem certo
        if not self.atualizar_estado_robo_csv(robo.id, "ocupado"):
            print(f"Não foi possível gravar em {self.dir_robos}. A tarefa não foi atribuída.")
            return
        tarefa.estado = "atribuida"
        tarefa.robo_atribuido = robo.id
        if not self.atualizar_tarefa_csv(tarefa):
            tarefa.estado = "pendente"
            tarefa.robo_atribuido = ""
            self.atualizar_estado_robo_csv(robo.id, "disponivel")
            print(f"Não foi possível gravar em {self.dir_tarefas}. A tarefa não foi atribuída.")
            return
        robo.estado = "ocupado"
        print(f"Tarefa {tarefa.id} atribuída ao robô {robo.id}.")
        print(f"Estado da tarefa: {tarefa.estado} | Estado do robô: {robo.estado}")

    #Executa uma tarefa já atribuída: gasta bateria, move o robô e conclui a tarefa
    def simular_execucao(self):
        if not self.lista_tarefas or not self.lista_robos or not self.lista_localizacoes:
            print("Carrega primeiro os datasets (opção 1).")
            return

        #só as tarefas que têm um robô e ainda não terminaram
        executaveis = []
        for tarefa in self.lista_tarefas:
            if tarefa.estado == "atribuida" or tarefa.estado == "em_execucao":
                executaveis.append(tarefa)
        if not executaveis:
            print("Não há tarefas atribuídas para executar.")
            return
        print("Tarefas que podem ser executadas:")
        for tarefa in executaveis:
            #print(f"  {tarefa.id:<6}{tarefa.estado:<13}{tarefa.origem:<6}-> {tarefa.destino:<6}{tarefa.robo_atribuido}") #antes: sem a bateria
            robo = self.procurar_robo(tarefa.robo_atribuido)
            bateria = f"{robo.bateria}%" if robo is not None else "-" #"-" se o robô não existir
            print(f"  {tarefa.id:<6}{tarefa.estado:<13}{tarefa.origem:<6}-> {tarefa.destino:<6}{tarefa.robo_atribuido:<6}bateria: {bateria}")

        while True:
            id_tarefa = input("ID da tarefa a executar (0 para cancelar): ").strip().upper()
            if id_tarefa == "0":
                return
            tarefa = self.procurar_tarefa(id_tarefa)
            if tarefa is None:
                print(f"Não existe nenhuma tarefa com o ID '{id_tarefa}'.")
                continue #volta a pedir o ID
            if tarefa not in executaveis:
                print(f"A tarefa {tarefa.id} está {tarefa.estado}: só podem ser executadas tarefas atribuídas ou em execução.")
                continue
            robo = self.procurar_robo(tarefa.robo_atribuido)
            if robo is None:
                print(f"A tarefa {tarefa.id} não está atribuída a um robô válido.")
                continue
            origem = self.procurar_localizacao(tarefa.origem)
            destino = self.procurar_localizacao(tarefa.destino)
            if origem is None or destino is None:
                print(f"A origem ou o destino da tarefa {tarefa.id} não existe.")
                continue
            break

        #consumo = distância * 0.2, em que a distância é a diferença entre os valores de referência
        distancia = abs(int(destino.distancia_base) - int(origem.distancia_base))
        consumo = distancia * 0.2
        bateria_antes = int(robo.bateria)
        bateria_depois = max(0, int(round(bateria_antes - consumo, 2))) #int arredonda para baixo; o max não deixa descer de 0

        #grava primeiro o robô; se a tarefa falhar, repõe o robô para os dois ficheiros baterem certo
        if not self.atualizar_estado_robo_csv(robo.id, "disponivel", bateria_depois, destino.codigo):
            print(f"Não foi possível gravar em {self.dir_robos}. A tarefa não foi executada.")
            return
        estado_antes = tarefa.estado
        tarefa.estado = "concluida"
        if not self.atualizar_tarefa_csv(tarefa):
            tarefa.estado = estado_antes
            self.atualizar_estado_robo_csv(robo.id, robo.estado, robo.bateria, robo.localizacao.split(",")[0])
            print(f"Não foi possível gravar em {self.dir_tarefas}. A tarefa não foi executada.")
            return

        robo.bateria = str(bateria_depois) #texto, como quando é lido do ficheiro
        robo.alterar_localizacao(f"{destino.codigo},{destino.nome},{destino.distancia_base}") #mesmo formato do carregamento
        robo.estado = "disponivel"

        print(f"Tarefa {tarefa.id} executada pelo robô {robo.id}.")
        print(f"Distância: {distancia} ({origem.codigo} -> {destino.codigo}) | Consumo: {consumo:.1f}%")
        print(f"Bateria: {bateria_antes}% -> {robo.bateria}% | Localização: {destino.codigo}")
        print(f"Estado da tarefa: {tarefa.estado} | Estado do robô: {robo.estado}")

    #Resumo da frota (total, robôs por estado e bateria média) e das tarefas por estado
    def apresentar_estado_frota(self):
        total_robos = 0
        soma_baterias = 0
        robos_por_estado = {"disponivel": 0, "ocupado": 0, "carregamento": 0, "indisponivel": 0}
        for robo in self.lista_robos:
            if robo.id == "id": #a primeira linha do ficheiro é o cabeçalho, não é um robô
                continue
            total_robos += 1
            soma_baterias += int(robo.bateria)
            if robo.estado in robos_por_estado:
                robos_por_estado[robo.estado] += 1

        if total_robos == 0: #também evita dividir por zero na média
            print("Carrega primeiro os datasets (opção 1).")
            return
        bateria_media = soma_baterias / total_robos

        print("=============== Estado da frota ===============")
        print(f"Total de robôs: {total_robos}")
        print(f"  Disponíveis:     {robos_por_estado['disponivel']}")
        print(f"  Ocupados:        {robos_por_estado['ocupado']}")
        print(f"  Em carregamento: {robos_por_estado['carregamento']}")
        print(f"  Indisponíveis:   {robos_por_estado['indisponivel']}")
        print(f"Bateria média da frota: {bateria_media:.1f}%")

        tarefas_por_estado = {"pendente": 0, "atribuida": 0, "em_execucao": 0, "concluida": 0, "cancelada": 0}
        total_tarefas = 0
        for tarefa in self.lista_tarefas:
            if tarefa.id == "id": #o cabeçalho do ficheiro não é uma tarefa
                continue
            total_tarefas += 1
            if tarefa.estado in tarefas_por_estado:
                tarefas_por_estado[tarefa.estado] += 1

        print("=============== Estado das tarefas ===============")
        #print(f"Total de tarefas: {len(self.lista_tarefas)}") #antes: contava tudo o que estivesse na lista
        print(f"Total de tarefas: {total_tarefas}")
        print(f"  Pendentes:   {tarefas_por_estado['pendente']}")
        print(f"  Atribuídas:  {tarefas_por_estado['atribuida']}")
        print(f"  Em execução: {tarefas_por_estado['em_execucao']}")
        print(f"  Concluídas:  {tarefas_por_estado['concluida']}")
        print(f"  Canceladas:  {tarefas_por_estado['cancelada']}")

    #Listar tarefas: A plataforma deve permitir apresentar todas as tarefas existentes
     #• Apresentar identificador, descrição, origem, destino, prioridade, estado e robô atribuído.
     #• Permitir distinguir tarefas pendentes, atribuídas, em execução, concluídas e canceladas.
    def listar_tarefas(self, escolha, acao, repeticao=True):
        while repeticao:
            if escolha == 0: #Verifica se o argumento "escolha" é 0
                repeticao = False #mete a variavel repeticao como falso, parando o loop

            #elif escolha == 1: #Verifica se o argumento "escolha" é 1
            elif escolha >= 1: #1 mostra todas; 2 a 6 filtram por estado
                if self.lista_tarefas:
                    estados = {2: "pendente", 3: "atribuida", 4: "em_execucao", 5: "concluida", 6: "cancelada"}
                    pos_alinhamento_lista = [7,26,10,10,13,14,0]
                    cabecalho = ["ID","Descricao","Origem","Destino","Prioridade","Estado","Robo"]
                    for posicao in range(len(cabecalho)):
                        print(f"{cabecalho[posicao]:<{pos_alinhamento_lista[posicao]}}",end="")
                    print()
                    total = 0
                    for tarefa in self.lista_tarefas:
                        if escolha != 1 and tarefa.estado != estados[escolha]:
                            continue #não é do estado pedido, passa à tarefa seguinte
                        #print(tarefa)
                        #tarefa_curtada = tarefa.split(",")
                        #if escolha == 2: #verifica se o argumento "escolha" é 2
                        robo_counter = 0
                        robo = tarefa.robo_atribuido or "Nenhum" #campo vazio = sem robô
                        campos = [tarefa.id, tarefa.descricao, tarefa.origem, tarefa.destino, tarefa.prioridade, tarefa.estado, robo]
                        #for item in tarefa:
                        for item in campos:
                            #print(item)
                            print(f"{item:<{pos_alinhamento_lista[robo_counter]}}",end="")
                            robo_counter += 1
                        print()
                        total += 1
                    print(f"Total: {total} tarefa(s)")
                else:
                    print("Ainda não há tarefas. Carrega primeiro os datasets (opção 1).")
                aguardar_input()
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
            elif escolha == 1:
                self.atribuir_tarefa()
                aguardar_input()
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
            elif escolha == 1:
                self.simular_execucao()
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
            elif escolha == 1:
                self.apresentar_estado_frota()
                aguardar_input()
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
            elif escolha == 1:
                self.alterar_tarefa()
                aguardar_input()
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
            elif escolha == 1:
                self.remover_tarefa()
                aguardar_input()
            if repeticao:
                escolha = is_valid_number(menu(acao), acoes[acao])
