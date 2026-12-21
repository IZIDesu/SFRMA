
animation_mode = True
animation_tick = 199999

def terminal_func(cls=False,cursor_mv=False,cursor_pos=[1,1]):
    if cls:
        print("\033[2J") #Limpa o terminal e coloca o cursor na primeira linha
    if cursor_mv:
        print(f"\r\033[{cursor_pos[1]};{cursor_pos[0]}H")



def aguardar_input(entrada="", #Texto ilustrado 
                   acao=False, #existe alguma alteração?
                   valor=False, #É para ser um valor valido?
                   lista=False #É para ser uma lista?
                   ):
    if acao:
        if entrada:
            print(f"{entrada} não é uma ação valida!")
        else:
            print(f"Introduza uma ação valida!")
        #terminal_func(cls=True, cursor_mv=True)
        #return()
    elif valor:
        if entrada:
            print(f"{entrada} não é um valor valido!")
        else:
            print(f"Introduza um valor valido!")
        #terminal_func(cls=True, cursor_mv=True)
        #return()
    elif lista:
        print(f"A lista: {entrada}\nNão é valida!")
    
    elif entrada:
        print(entrada)

    input(f"(pressione ENTER para continuar)")
    terminal_func(cls=True, cursor_mv=True)



#A função "is_valid_number" que serve para: 
    #validar se a string que é atribuida ao Parâmetro "string" é um numero, com o alcançe 
    # maximo do da lista/array atribuido ao Parâmetro "array" e 
    #por defeito retorna o numero inteiro e quando dá erro retorna -1, ou se quiser que retorne o 
    # booleano em vez do numero coloca se o argumento "return_int" a "False"

def is_valid_number(string,array,return_int=True):
    if string.strip().isdigit(): #Verificação se o argumento "string" é um inteiro
        if 0>int(string) or (len(array)-1)<int(string): #verifica se o inteiro corresponde a um item da lista
            aguardar_input(int(string),acao=True) #imprime uma mensagem informativa ao utilizador e espera que o utilizador carregue no enter
            return(-1) #retorna "-1"
        if return_int: #verifica se o argumento "return_int" é True
            return(int(string)) #retorna a string "string" num numero inteiro
        else: #se nenhuma das condições enteriores for verdadeira
            return(True) #retorna "True"
    else: #se a verificação isdigit() for falsa
        aguardar_input(string,valor=True) #imprime uma mensagem informativa ao utilizador e espera que o utilizador carregue no enter
        return(-1) #retorna "-1"



    #A função "menu" que serve para:
    # ilustrar fácilmente o menu com cabeçalho e as opções
    # deixa o utilizador introduzir a opção e retorna a mesma


def menu(numero_do_menu=0,input_on=True,input_on_text=None,no_menu=False,title=False,list_acoes=False):
    if not no_menu: #Verifica se o argumento "no_menu" for "False"
        if numero_do_menu == 0: #Verifica se o argumento "numero_do_menu" é 0
            print(f"=============== ROBOFLEET ===============") #imprime o cabeçalho
        else: #Verifica se o argumento "numero_do_menu" é diferente de 0
            #print(title)
            if title:
                print(f"=============== {title} ===============")
            else:
                print(f"=============== {acoes[0][numero_do_menu]} ===============") #imprime o cabeçalho da respetiva instrução
        if list_acoes:
            for acao in range(len(list_acoes)): #loop para ilustrar todas as opções do menu
                print(f"{acao:>2}. {list_acoes[acao]}") #ilustra o numero da ação mais a ação em si
        elif list_acoes == None:
            pass
        else:
            for acao in range(len(acoes[numero_do_menu])): #loop para ilustrar todas as opções do menu
                print(f"{acao:>2}. {acoes[numero_do_menu][acao]}") #ilustra o numero da ação mais a ação em si
    if input_on: #Verifica se o argumento "input_on" é "True"
        if input_on_text:
            resposta = input(input_on_text)
        else:
            resposta = input("Escolha uma opção:\n") #imprime a mensagem ao utilizador
        terminal_func(True, True) #Limpa o terminal e coloca o cursor na primeira linha
        return(resposta) #retorna a mensagem que o utilizador introduziu

lista_prioridades = ["baixa", "media", "alta"]
acoes = [#menu inicial
        ["Sair",
         "Carregar datasets",
         "Listar robos",
         "Consultar robo",
         "Listar localizacoes",
         "Criar tarefa",
         "Listar tarefas",
         "Atribuir tarefa a um robo",
         "Executar tarefa",
         "Carregar bateria de um robo", 
         "Consultar estado da frota", 
         "Editar tarefa", 
         "Apagar tarefa",
         "Guardar"],

        #menu do dataset: A plataforma deve permitir carregar os dados a partir dos ficheiros CSV fornecidos no Moodle: robots.csv, locations.csv e tasks.csv
         #O ficheiro de tarefas poderá conter tarefas iniciais e deverá incluir, no mínimo: identificador, descrição, origem, destino, prioridade e estado.
        ["Sair", 
         "Carregar datasets"],

        #menu da listagem dos robôs
         #• Apresentar, pelo menos, identificador, modelo, bateria, localização e estado.
         #• A listagem deverá ser ordenada pelo identificador do robô.
        ["Sair", 
         "Apresentar toda a informação",
         "Apresentar informação reduzida",
         "Apresentar apenas os disponiveis",
         "Apresentar apenas os indisponiveis",
         "Apresentar apenas os ocupados",
         "Apresentar apenas os a carregar"],

        #menu da consulta dos robôs
         #• Pesquisar o robô pelo identificador.
         #• Informar o utilizador caso o robô não exista.
        ["Sair",
         "introduza o ID do robô pretende consultar [ex:R001]"],

        #Listar localizacoes
         #• Apresentar código, nome e distância/valor de referência associado.
         #• Ordenar a listagem alfabeticamente pelo nome ou pelo código.
        ["Sair",
         "Listar todos os robôs",
         "Listar robô particular",], 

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
        ["Sair",
         "Criar tarefa",], 

        #Listar tarefas: A plataforma deve permitir apresentar todas as tarefas existentes
         #• Apresentar identificador, descrição, origem, destino, prioridade, estado e robô atribuído.
         #• Permitir distinguir tarefas pendentes, atribuídas, em execução, concluídas e canceladas.
        ["Sair",
         "Listar tarefas",
         "Listar pendentes",
         "Listar tarefas atribuidas",
         "Listar tarefas em execucao",
         "Listar tarefas cancelada", 
         "Listar tarefas concluida"],
        
        #Atribuir tarefa a um robo: A plataforma deve permitir atribuir uma tarefa pendente a um robô.
         #• O robô deve existir e estar disponível.
         #• O robô deve possuir um nível de bateria igual ou superior a 25%.
         #• A tarefa deve encontrar-se no estado pendente.
         #• Após a atribuição, a tarefa passa ao estado atribuída e o robô passa ao estado ocupado.
        ["Sair",
         "Atribuir tarefa a um robo"], 

        #Executar tarefa: A plataforma deve simular a execução de uma tarefa previamente atribuída a um robô.
         #• A tarefa deve estar atribuída a um robô válido.
         #• A execução deve calcular um consumo de bateria com base numa regra: Exemplo: 𝑐𝑜𝑛𝑠𝑢𝑚𝑜 = 𝑑𝑖𝑠𝑡â𝑛𝑐𝑖𝑎 ∗ 0.2
         #Nota: bateria não pode ficar abaixo de 0%
         #• No final da execução, a localização do robô deve passar a corresponder ao destino da
         #tarefa.
         #• A tarefa deve passar ao estado concluída e o robô deve regressar ao estado disponível.
        ["Sair",
         "Executar tarefa"], 

        #Carregar bateria de um robo: A plataforma deve permitir simular o carregamento da bateria de um robô.
         #• O robô deve existir.
         #• O carregamento deve atualizar o nível de bateria para 100%.
         #• O estado do robô deve ser atualizado de forma coerente durante e após o carregamento.
        ["Sair",
         "Escolher robô para ser carrgado"], 

        #Consultar estado da frota: A plataforma deve apresentar um resumo do estado da frota e das tarefas
         #• Apresentar o número total de robôs.
         #• Apresentar quantos robôs se encontram disponíveis, ocupados, em carregamento e indisponíveis.
         #• Calcular e apresentar a bateria média da frota.
        ["Sair",
         "Consultar estado da frota"], 

        #Editar tarefa: A plataforma deve permitir alterar uma tarefa existente.
         #• Pesquisar a tarefa pelo seu identificador.
         #• Permitir alterar descrição, origem, destino e prioridade.
         #• Não permitir alterações incoerentes com o estado da tarefa, por exemplo alterar uma tarefa já concluída.
        ["Sair",
         "Editar tarefa"], 

        #Apagar tarefa: A plataforma deve permitir remover uma tarefa existente.
         #• Pesquisar a tarefa pelo seu identificador.
         #• Apenas tarefas pendentes ou canceladas poderão ser removidas.
         #• Após a remoção, apresentar confirmação ao utilizador.
        ["Sair",
         "Apagar Tarefa"], 

        #Guardar: A plataforma deve conseguir guardar as alterações feitas
         #• Guardar nos dataset as alterações nos devidos dataset
        ["Sair",
         "Guardar nos datasets"],
]


def write_file(diretoria,linha,coluna,text):
    with open(dir_robos,"r+") as f_robots:
        linhas = f_robots.readlines()
        colunas = linhas[linha].strip("\n").split(",")
        colunas[coluna] = text

        linhas[linha] = ",".join(colunas) + "\n"

        f_robots.seek(0) #coloca o "cursor" no inicio do ficheiro
        f_robots.writelines(linhas) #escreve no ficheiro
        f_robots.truncate() #remove "lixo" que é adicionado quando escrevo no ficheiro