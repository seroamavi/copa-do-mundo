import json
import os

ARQUIVO_DADOS = 'dados.json'

def carregar_dados():
    """Carrega os dados do arquivo JSON. Se não existir, retorna dados padrão."""
    if os.path.exists(ARQUIVO_DADOS):
        try:
            with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("Erro ao ler o arquivo de dados. Iniciando com dados padrão.")
    
    # Dados mínimos (pelo menos 8 seleções)
    return {
        "Brasil": {"edicoes": [1930, 1934, 1938, 1950, 1954, 1958, 1962, 1966, 1970, 1974, 1978, 1982, 1986, 1990, 1994, 1998, 2002, 2006, 2010, 2014, 2018, 2022]},
        "Alemanha": {"edicoes": [1934, 1938, 1954, 1958, 1962, 1966, 1970, 1974, 1978, 1982, 1986, 1990, 1994, 1998, 2002, 2006, 2010, 2014, 2018, 2022]},
        "Italia": {"edicoes": [1934, 1938, 1950, 1954, 1962, 1966, 1970, 1974, 1978, 1982, 1986, 1990, 1994, 1998, 2002, 2006, 2010, 2014]},
        "Argentina": {"edicoes": [1930, 1934, 1958, 1962, 1966, 1974, 1978, 1982, 1986, 1990, 1994, 1998, 2002, 2006, 2010, 2014, 2018, 2022]},
        "Franca": {"edicoes": [1930, 1934, 1938, 1954, 1958, 1966, 1978, 1982, 1986, 1998, 2002, 2006, 2010, 2014, 2018, 2022]},
        "Inglaterra": {"edicoes": [1950, 1954, 1958, 1962, 1966, 1970, 1982, 1986, 1990, 1998, 2002, 2006, 2010, 2014, 2018, 2022]},
        "Espanha": {"edicoes": [1934, 1950, 1962, 1966, 1978, 1982, 1986, 1990, 1994, 1998, 2002, 2006, 2010, 2014, 2018, 2022]},
        "Uruguai": {"edicoes": [1930, 1950, 1954, 1962, 1966, 1970, 1974, 1986, 1990, 2002, 2010, 2014, 2018, 2022]}
    }

def salvar_dados(dados):
    """Salva os dados no arquivo JSON."""
    with open(ARQUIVO_DADOS, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4)

def exibir_menu():
    print("\n" + "="*45)
    print(" 🏆 SISTEMA DE PARTICIPAÇÕES NA COPA 🏆 ")
    print("="*45)
    print("1. Buscar seleção")
    print("2. Listar todas as seleções")
    print("3. Identificar seleção com mais participações")
    print("4. Seleções em uma edição específica")
    print("5. Cadastrar nova seleção")
    print("6. Adicionar participação a uma seleção")
    print("7. Remover seleção")
    print("0. Sair")
    print("="*45)

def buscar_selecao(dados):
    nome = input("Digite o nome da seleção: ").strip().title()
    if nome in dados:
        edicoes = sorted(dados[nome]["edicoes"])
        qtd = len(edicoes)
        print(f"\n✅ {nome} participou de {qtd} edições da Copa do Mundo.")
        print(f"Edições: {', '.join(map(str, edicoes))}")
    else:
        print(f"\n❌ Seleção '{nome}' não encontrada.")

def listar_todas(dados):
    if not dados:
        print("\n❌ Nenhuma seleção cadastrada.")
        return
    
    print("\n" + "-"*35)
    print(f"{'Seleção':<20} | {'Participações':<12}")
    print("-" * 35)
    # Ordenar por nome para ficar mais bonito
    for nome in sorted(dados.keys()):
        qtd = len(dados[nome]["edicoes"])
        print(f"{nome:<20} | {qtd:>12}")
    print("-" * 35)

def selecao_mais_participacoes(dados):
    if not dados:
        print("\n❌ Nenhuma seleção cadastrada.")
        return
    
    mais_participacoes = 0
    selecoes_topo = []
    
    for nome, info in dados.items():
        qtd = len(info["edicoes"])
        if qtd > mais_participacoes:
            mais_participacoes = qtd
            selecoes_topo = [nome]
        elif qtd == mais_participacoes:
            selecoes_topo.append(nome)
            
    print(f"\n⭐ Maior número de participações: {mais_participacoes}")
    print(f"Seleção(ões): {', '.join(selecoes_topo)}")

def selecoes_por_edicao(dados):
    ano_str = input("Digite o ano da edição (ex: 2002): ")
    try:
        ano = int(ano_str)
    except ValueError:
        print("\n❌ Ano inválido. Digite apenas números.")
        return
        
    participantes = []
    for nome, info in dados.items():
        if ano in info["edicoes"]:
            participantes.append(nome)
            
    if participantes:
        print(f"\n⚽ {len(participantes)} seleções registradas participaram em {ano}:")
        for p in sorted(participantes):
            print(f" - {p}")
    else:
        print(f"\n❌ Nenhuma seleção registrada participou no ano de {ano}.")

def cadastrar_selecao(dados):
    nome = input("Digite o nome da nova seleção: ").strip().title()
    if nome in dados:
        print("\n❌ Seleção já cadastrada! Use a opção de adicionar participação.")
        return
        
    ano_str = input("Digite o ano da primeira participação registrada: ")
    try:
        ano = int(ano_str)
    except ValueError:
        print("\n❌ Ano inválido. Operação cancelada.")
        return
        
    dados[nome] = {"edicoes": [ano]}
    print(f"\n✅ Seleção '{nome}' cadastrada com sucesso!")

def adicionar_participacao(dados):
    nome = input("Digite o nome da seleção: ").strip().title()
    if nome not in dados:
        print(f"\n❌ Seleção '{nome}' não encontrada. Cadastre a seleção primeiro.")
        return
        
    ano_str = input("Digite o ano da nova participação: ")
    try:
        ano = int(ano_str)
    except ValueError:
        print("\n❌ Ano inválido. Operação cancelada.")
        return
        
    if ano in dados[nome]["edicoes"]:
        print(f"\n⚠️ O ano {ano} já está registrado para a seleção '{nome}'.")
    else:
        dados[nome]["edicoes"].append(ano)
        print(f"\n✅ Participação em {ano} adicionada para '{nome}'.")

def remover_selecao(dados):
    nome = input("Digite o nome da seleção que deseja remover: ").strip().title()
    if nome in dados:
        confirmacao = input(f"Tem certeza que deseja remover '{nome}'? (s/n): ").strip().lower()
        if confirmacao == 's':
            del dados[nome]
            print(f"\n✅ Seleção '{nome}' removida com sucesso.")
        else:
            print("\n⚠️ Operação cancelada.")
    else:
        print(f"\n❌ Seleção '{nome}' não encontrada.")

def main():
    dados = carregar_dados()
    
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == '1':
            buscar_selecao(dados)
        elif opcao == '2':
            listar_todas(dados)
        elif opcao == '3':
            selecao_mais_participacoes(dados)
        elif opcao == '4':
            selecoes_por_edicao(dados)
        elif opcao == '5':
            cadastrar_selecao(dados)
        elif opcao == '6':
            adicionar_participacao(dados)
        elif opcao == '7':
            remover_selecao(dados)
        elif opcao == '0':
            print("\nSalvando dados...")
            salvar_dados(dados)
            print("Saindo... Obrigado por usar o sistema da Copa do Mundo!")
            break
        else:
            print("\n❌ Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
