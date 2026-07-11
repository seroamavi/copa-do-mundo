# Copa do Mundo - Participações por Seleção

Este projeto é um sistema simples desenvolvido em Python para gerenciar e analisar as participações de diferentes seleções nas edições da Copa do Mundo. 
Ele foi desenvolvido como Trabalho Final da disciplina de Estrutura de Dados (AED).

## 1. Modelagem e Estrutura de Dados (Dicionários)

A estrutura central de armazenamento escolhida para este sistema foi um **dicionário de dicionários**. O dicionário principal armazena todas as seleções cadastradas da seguinte forma:

```python
dados = {
    "Brasil": {
        "edicoes": [1930, 1934, 1938, 1950, 1954, 1958, 1962, 1966, 1970, 1974, 1978, 1982, 1986, 1990, 1994, 1998, 2002, 2006, 2010, 2014, 2018, 2022]
    },
    "Alemanha": {
        "edicoes": [1934, 1938, 1954, 1958, 1962, 1966, 1970, 1974, 1978, 1982, 1986, 1990, 1994, 1998, 2002, 2006, 2010, 2014, 2018, 2022]
    }
}
```

**Justificativa das chaves:**
- A chave principal do dicionário é o **nome da seleção** (uma string, ex: `"Brasil"`, `"Alemanha"`). Escolhi o nome da seleção como chave porque ele atende aos requisitos de ser *hashable* (strings em Python são imutáveis e hashable) e é *único* no contexto do domínio (não existem duas seleções diferentes de países independentes com o mesmo exato nome).
- O valor associado a essa chave é outro dicionário que permite escalabilidade para o futuro. Atualmente, ele armazena a chave `"edicoes"`, que mapeia para uma lista de anos (inteiros). O uso do dicionário aninhado garante que no futuro poderíamos facilmente adicionar novas informações como `"titulos"` ou `"jogadores_destaque"` sem alterar a estrutura base do acesso.

## 2. Funcionalidades Implementadas

O sistema conta com 7 funcionalidades principais acessíveis através de um menu interativo no terminal:

**Consultas e Análises:**
1. **Buscar seleção:** Recebe o nome de uma seleção e exibe o número total de copas disputadas e os respectivos anos.
2. **Listar todas as seleções:** Exibe uma tabela formatada em texto de todas as seleções cadastradas e a quantidade de edições de que participaram.
3. **Identificar seleção com mais participações:** Calcula e exibe a(s) seleção(ões) que tem o maior número de edições da copa na lista.
4. **Seleções em uma edição específica:** Recebe um ano de edição (ex: 2002) e retorna todas as seleções presentes nos registros que participaram naquele ano.

**Modificação de Dados:**
5. **Cadastrar nova seleção:** Adiciona uma seleção inexistente no dicionário, registrando o ano de sua primeira participação.
6. **Adicionar participação a uma seleção:** Insere o ano de uma nova edição em que a seleção jogou à lista de edições já existente, evitando anos duplicados.
7. **Remover seleção:** Deleta o registro completo de uma seleção do sistema mediante confirmação.

*Desafio Extra Implementado*: **Persistência de Dados via JSON**. Os dados são carregados do arquivo `dados.json` na inicialização do programa e salvos automaticamente quando o programa é encerrado, mantendo a integridade das informações entre execuções.

## 3. Instruções de Execução

**Pré-requisitos:** Python 3.x instalado na máquina.

Para executar o programa, abra o terminal (ou prompt de comando), navegue até a pasta do projeto e execute:

```bash
python3 main.py
```

O sistema exibirá um menu. Digite o número correspondente à operação desejada e siga as instruções na tela. 
O programa criará automaticamente o arquivo `dados.json` com algumas seleções pré-cadastradas (Brasil, Alemanha, Itália, etc.) caso o arquivo ainda não exista.

## 4. Relatório de Uso de IA

1. **Quais ferramentas de IA foram utilizadas, se houver:** O sistema foi idealizado (perguntei qual seria a melhor escolha de tema e como estruturar) e revisado com auxílio de assistente virtual baseada em IA (Gemini), usando agentes (Antigravity CLI).
2. **Para quais finalidades a IA foi utilizada:** A IA auxiliou na ideação da estrutura do programa (design das funcionalidades requeridas) e foi utilizada na geração do `README.md`.
3. **Quais partes do trabalho tiveram apoio da IA, como ideias, código, revisão, testes ou explicações:** A ideia de tema, a criação deste arquivo `README.md` e arevisão.
4. **Quais partes foram escritas, modificadas, testadas ou decididas por você:** As decisões referentes à arquitetura do dicionário central, à escolha das chaves a serem utilizadas, os ajustes visuais nos menus de `print()` (formatação de texto), o main.py, a revisão das validações e execução de comandos Git.
5. **Que respostas da IA foram aceitas, adaptadas ou rejeitadas:** A estrutura proposta pela IA com base nas orientações descritas no arquivo de assignment fornecido pelo professor foram inteiramente aceitas, mas eu certifiquei-me de que cobriam todos os requisitos obrigatórios, como validação de inputs (tratamento de caso de borda para número não inserido e chave ausente).
6. **Que erros, limitações ou sugestões inadequadas foram identificadas nas respostas da IA:** A IA tendia a ser complexa demais de início se não fosse bem comandada. O desafio foi garantir que ela se restringisse a não usar bibliotecas externas proibidas como `pandas`, limitando o uso a `json` para persistência, tal qual instruído.
