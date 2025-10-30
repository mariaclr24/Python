# ------------------------------------------------------------
# INTRODUÇÃO AO PYTHON
# ------------------------------------------------------------

# Comentários
# Linhas que começam com # são comentários — o Python as ignora.
# Usamos comentários para explicar o código e torná-lo mais legível.

"""
Este é um comentário
de várias linhas.
Também é ignorado pelo Python.
"""

# Indentação
# O Python usa indentação (espaços no início da linha) para definir blocos de código.
# Exemplo:
idade = 18

if idade >= 18:
    print("É maior de idade.")  # Este bloco está dentro do 'if'
else:
    print("É menor de idade.")  # Este bloco está dentro do 'else'


# Sensibilidade a maiúsculas e minúsculas
variavel = 10
Variavel = 20
print(variavel)   # 10
print(Variavel)   # 20
# São variáveis diferentes!

# Ponto e vírgula
# O Python não precisa de ponto e vírgula no fim de cada linha.
# Mas se quiser, pode usar para colocar várias instruções na mesma linha:
x = 1; y = 2; z = 3
print(x, y, z)


# Uso de parênteses
# Servem para agrupar expressões e chamadas de funções:
resultado = (2 + 3) * 4
print("Resultado:", resultado)


# Inteiros (int)
idade = 25
quantidade = 100
print("Idade:", idade)
print("Quantidade:", quantidade)

# Flutuantes (float)
preco = 9.99
altura = 1.75
print("Preço:", preco)
print("Altura:", altura)

# Cadeias de texto (strings)
nome = "Juan"
mensagem = 'Olá, mundo!'
print("Nome:", nome)
print("Mensagem:", mensagem)

# Caracteres especiais com \ (escape)
texto = "Ela disse: \"Python é incrível!\""
print(texto)

# Strings de várias linhas
descricao = """Python é uma linguagem poderosa,
fácil de aprender e muito utilizada em diversas áreas."""
print(descricao)

# Booleanos (True / False)
é_maior_de_idade = True
tem_desconto = False
print("Maior de idade?", é_maior_de_idade)
print("Tem desconto?", tem_desconto)


# Declarando e atribuindo valores
nome = "Maria"
idade = 30
altura = 1.68
é_estudante = True

print("Nome:", nome)
print("Idade:", idade)
print("Altura:", altura)
print("É estudante?", é_estudante)

# Atribuição múltipla
a = b = c = 10
print("A:", a, "B:", b, "C:", c)


# Nomes válidos:
idade = 20
nome_completo = "Carlos Silva"
total_vendas = 350.75
_contador = 1

# Nomes inválidos (erros):
# 1idade = 20
# nome-completo = "João"
# if = 10  # 'if' é uma palavra reservada

# OPERADORES ARITMÉTICOS
# Usados para realizar cálculos matemáticos.

a = 10
b = 3

soma = a + b                # 13
subtracao = a - b           # 7
multiplicacao = a * b       # 30
divisao = a / b             # 3.333333333
divisao_inteira = a // b    # 3  → descarta a parte decimal
modulo = a % b              # 1  → resto da divisão
exponenciacao = a ** b      # 1000 (10 elevado a 3)

print("Soma:", soma)
print("Subtração:", subtracao)
print("Multiplicação:", multiplicacao)
print("Divisão:", divisao)
print("Divisão inteira:", divisao_inteira)
print("Módulo:", modulo)
print("Exponenciação:", exponenciacao)


# OPERADORES DE COMPARAÇÃO
# Usados para comparar dois valores — o resultado é sempre True ou False.

a = 10
b = 3

igual = a == b              # False
diferente = a != b          # True
maior_que = a > b           # True
menor_que = a < b           # False
maior_ou_igual = a >= b     # True
menor_ou_igual = a <= b     # False

print("\nOperadores de comparação:")
print("a == b:", igual)
print("a != b:", diferente)
print("a > b:", maior_que)
print("a < b:", menor_que)
print("a >= b:", maior_ou_igual)
print("a <= b:", menor_ou_igual)


# OPERADORES LÓGICOS
# Usados para combinar expressões booleanas.

a = 10
b = 3

resultado_and = (a > 5) and (b < 5)   # True → ambas verdadeiras
resultado_or = (a > 15) or (b < 5)    # True → uma delas é verdadeira
resultado_not = not (a > 5)           # False → inverte o resultado

print("\nOperadores lógicos:")
print("Resultado AND:", resultado_and)
print("Resultado OR:", resultado_or)
print("Resultado NOT:", resultado_not)


# PRECEDÊNCIA DE OPERADORES
# Python segue regras de prioridade ao avaliar expressões.
# Ordem geral:
# 1. Parênteses ()
# 2. Exponenciação **
# 3. Multiplicação, Divisão, Divisão inteira e Módulo (* / // %)
# 4. Soma e Subtração (+ -)
# 5. Comparações (==, !=, >, <, >=, <=)
# 6. Operadores lógicos (not, and, or)

# Exemplo:
resultado = (2 + 3) * 4 ** 2 > 30 and not (10 < 5)
# Passo a passo:
# 1. Parênteses → (2 + 3) = 5
# 2. Exponenciação → 4 ** 2 = 16
# 3. Multiplicação → 5 * 16 = 80
# 4. Comparação → 80 > 30 → True
# 5. not (10 < 5) → not False → True
# 6. True and True → True

print("\nResultado da expressão:", resultado)  # True


# Atribuições combinadas
# Python permite simplificar operações matemáticas com o mesmo valor:
x = 10
x += 5   # Equivale a x = x + 5
x -= 2   # Equivale a x = x - 2
x *= 3   # Equivale a x = x * 3
x /= 4   # Equivale a x = x / 4

print("\nResultado final de x:", x)
# ESTRUTURA IF
# Executa um bloco de código se uma condição for verdadeira.

idade = 18

if idade >= 18:
    print("Você é maior de idade.")


# ESTRUTURA IF-ELSE
# Permite definir um bloco alternativo quando a condição não é verdadeira.

idade = 15

if idade >= 18:
    print("Você é maior de idade.")
else:
    print("Você é menor de idade.")


# ESTRUTURA IF-ELIF-ELSE
# Usada quando há várias condições possíveis.

nota = 85

if nota >= 90:
    print("Excelente")
elif nota >= 80:
    print("Muito bom")
elif nota >= 70:
    print("Bom")
else:
    print("Precisa melhorar")

# ESTRUTURA FOR
# Usada para percorrer sequências (listas, strings, tuplas, etc.)

frutas = ["maçã", "banana", "laranja"]

for fruta in frutas:
    print("Fruta:", fruta)

# Também podemos usar range() para gerar números:
print("\nContagem com range:")
for i in range(5):
    print(i)  # Imprime números de 0 a 4

# ESTRUTURA WHILE
# Repete enquanto a condição for verdadeira.

contador = 0

while contador < 5:
    print("Contador:", contador)
    contador += 1  # Incrementa +1 a cada iteração

# Cuidado: se a condição nunca for falsa, o loop será infinito!

# CONTROLE DE LOOPS
# Comandos especiais: break, continue e pass

# BREAK → Interrompe o loop imediatamente
contador = 0

while True:
    print("Contando:", contador)
    contador += 1

    if contador == 5:
        print("Encerrando o loop com break!")
        break  # Sai do loop quando contador == 5

# CONTINUE → Pula o restante do bloco e vai para a próxima iteração
print("\nNúmeros ímpares de 0 a 9:")
for i in range(10):
    if i % 2 == 0:
        continue  # Pula os números pares
    print(i)

# PASS → Faz nada (placeholder)
# Usado quando o código ainda será escrito no futuro.
for i in range(5):
    pass  # Ainda vou implementar algo aqui depois


# DICA EXTRA: COMBINANDO CONDIÇÕES EM LOOPS
# Podemos combinar if, elif, else e loops para criar fluxos mais complexos.

for numero in range(1, 11):
    if numero % 3 == 0 and numero % 5 == 0:
        print(f"{numero}: Múltiplo de 3 e 5")
    elif numero % 3 == 0:
        print(f"{numero}: Múltiplo de 3")
    elif numero % 5 == 0:
        print(f"{numero}: Múltiplo de 5")
    else:
        print(f"{numero}: Não é múltiplo de 3 nem de 5")


# ARRAYS EM PYTHON
# Para trabalhar com arrays, precisamos importar o módulo "array".

import array

# CRIAÇÃO DE ARRAYS
# Sintaxe: array.array(tipo, [elementos])
# O argumento 'tipo' define o tipo de dado que o array vai conter.
# Exemplos de códigos de tipo:
# 'i' → inteiros (int)
# 'f' → números de ponto flutuante (float)
# 'u' → caracteres Unicode

# Criando um array de inteiros
numeros = array.array('i', [1, 2, 3, 4, 5])
print("Array de números inteiros:", numeros)

# Criando um array de floats
alturas = array.array('f', [1.75, 1.68, 1.82])
print("Array de alturas:", alturas)

# ACESSO AOS ELEMENTOS
print("\nPrimeiro elemento:", numeros[0])
print("Último elemento:", numeros[-1])

# Modificando elementos (arrays são mutáveis)
numeros[2] = 99
print("Array após modificação:", numeros)

# MÉTODOS DE ARRAYS

# Adicionar elemento no final
numeros.append(6)
print("\nApós append:", numeros)

# Inserir elemento em posição específica
numeros.insert(1, 50)
print("Após insert:", numeros)

# Remover elemento pelo valor
numeros.remove(99)
print("Após remove:", numeros)

# Remover pelo índice (usando pop)
removido = numeros.pop(2)
print("Após pop:", numeros)
print("Elemento removido:", removido)

# Tamanho do array
print("\nTamanho do array:", len(numeros))

# Soma, máximo e mínimo (funcionam como em listas)
print("Soma dos elementos:", sum(numeros))
print("Maior elemento:", max(numeros))
print("Menor elemento:", min(numeros))

# ITERANDO SOBRE UM ARRAY
print("\nElementos do array:")
for num in numeros:
    print(num)

# FATIAMENTO (SLICE)
print("\nPrimeiros 3 elementos:", numeros[:3])
print("Do 2º até o último:", numeros[1:])
print("Elementos alternados:", numeros[::2])

# ARRAYS DE COMPREENSÃO (SIMILAR À LIST COMPREHENSION)
# O módulo array não tem compreensão nativa, mas podemos criar arrays
# a partir de compreensões de listas.

pares = array.array('i', [x for x in range(10) if x % 2 == 0])
print("\nArray de números pares:", pares)

# CONVERTENDO ENTRE LISTA E ARRAY
lista = [10, 20, 30]
array_convertido = array.array('i', lista)
print("\nLista convertida em array:", array_convertido)

# Convertendo array para lista
lista_convertida = array_convertido.tolist()
print("Array convertido em lista:", lista_convertida)


# TUPLAS EM PYTHON

# Criação de tuplas
ponto = (3, 4)
minha_tupla = (1, 2, 3, 2, 4, 2)

# Acesso aos elementos (índices começam em 0)
print("Primeiro elemento de ponto:", ponto[0])  # 3
print("Segundo elemento de ponto:", ponto[1])  # 4

# Tuplas são imutáveis
# As linhas abaixo causariam erro se descomentadas:
# ponto[0] = 10      # não é permitido
# ponto.append(5)    # não existe append para tuplas

# Métodos úteis
# index() → retorna o índice da primeira ocorrência do elemento
print("\nÍndice da primeira ocorrência de 2:", minha_tupla.index(2))        # 1
print("Índice de 2 a partir do índice 2:", minha_tupla.index(2, 2))         # 3
print("Índice de 2 entre índice 2 e 4:", minha_tupla.index(2, 2, 4))        # 3

# count() → conta quantas vezes um elemento aparece na tupla
print("\nNúmero de vezes que 2 aparece:", minha_tupla.count(2))             # 3

# len() → comprimento da tupla
print("Tamanho da tupla:", len(minha_tupla))                                 # 6

# Iterando sobre uma tupla
print("\nElementos da tupla minha_tupla:")
for elemento in minha_tupla:
    print(elemento)

# Tuplas podem conter elementos de tipos diferentes
dados = ("Juan", 25, 1.75, True)
print("\nTupla com tipos variados:", dados)

# Tuplas aninhadas
matriz = ((1, 2), (3, 4), (5, 6))
print("\nMatriz 3x2 (tupla de tuplas):", matriz)
print("Elemento linha 2, coluna 1:", matriz[1][0])  # 3
# DICIONÁRIOS EM PYTHON

# Criação de dicionários
# Um dicionário armazena pares chave-valor.
pessoa = {"nome": "João", "idade": 25, "cidade": "Madri"}

# Acesso aos valores
print("Nome:", pessoa["nome"])      # João
print("Idade:", pessoa["idade"])    # 25
print("Cidade:", pessoa["cidade"])  # Madri

# Usando get() → retorna o valor de uma chave ou None se não existir
print("Profissão:", pessoa.get("profissao"))          # None
print("Profissão (com padrão):", pessoa.get("profissao", "Não informado"))  # Não informado

# Métodos comuns de dicionários

# keys() → retorna todas as chaves
print("\nChaves:", pessoa.keys())

# values() → retorna todos os valores
print("Valores:", pessoa.values())

# items() → retorna todos os pares chave-valor
print("Itens:", pessoa.items())

# update() → atualiza o dicionário com outro dicionário
pessoa.update({"profissao": "Engenheiro"})
print("\nDicionário após update:", pessoa)

# Adicionar ou modificar elementos
pessoa["idade"] = 26            # Modificando valor
pessoa["pais"] = "Espanha"      # Adicionando novo par chave-valor
print("\nDicionário atualizado:", pessoa)

# Remover elementos
# pop() → remove e retorna o valor de uma chave
removido = pessoa.pop("cidade")
print("\nElemento removido (cidade):", removido)
print("Dicionário após remoção:", pessoa)

# del → remove um par chave-valor sem retornar
del pessoa["pais"]
print("Dicionário após del:", pessoa)

# clear() → remove todos os elementos
# pessoa.clear()
# print("Dicionário após clear:", pessoa)

# Iterando sobre dicionários
print("\nIterando sobre chaves e valores:")
for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")

# CONJUNTOS (SETS) EM PYTHON

# Criação de conjuntos
frutas = {"maçã", "banana", "laranja"}       # Usando chaves
numeros = set([1, 2, 3, 4, 5])               # Usando a função set()

print("Conjunto de frutas:", frutas)
print("Conjunto de números:", numeros)

# Operações básicas de conjuntos

conjunto1 = {1, 2, 3}
conjunto2 = {3, 4, 5}

# União → elementos presentes em qualquer conjunto
uniao = conjunto1 | conjunto2
print("\nUnião:", uniao)  # {1, 2, 3, 4, 5}

# Interseção → elementos presentes em ambos os conjuntos
intersecao = conjunto1 & conjunto2
print("Interseção:", intersecao)  # {3}

# Diferença → elementos do primeiro conjunto que não estão no segundo
diferenca = conjunto1 - conjunto2
print("Diferença:", diferenca)  # {1, 2}

# Diferença simétrica → elementos que estão em apenas um dos conjuntos
diferenca_simetrica = conjunto1 ^ conjunto2
print("Diferença simétrica:", diferenca_simetrica)  # {1, 2, 4, 5}

# Métodos de conjuntos

frutas = {"maçã", "banana", "laranja"}

# add() → adiciona um elemento ao conjunto
frutas.add("pera")
print("\nApós add:", frutas)

# remove() → remove o elemento. Gera erro se não existir
frutas.remove("banana")
print("Após remove:", frutas)

# discard() → remove o elemento se existir, não gera erro se não existir
frutas.discard("uva")  # "uva" não está no conjunto, não gera erro
print("Após discard:", frutas)

# clear() → remove todos os elementos
frutas.clear()
print("Após clear:", frutas)  # set()

# Iterando sobre um conjunto
numeros = {1, 2, 3, 4, 5}

print("\nIterando sobre o conjunto de números:")
for numero in numeros:
    print(numero)

# Observações finais
# - Conjuntos não têm ordem → não é possível acessar elementos por índice
# - Todos os elementos são únicos → duplicatas são automaticamente removidas
# - Útil para remover duplicatas, verificar existência e operações matemáticas

# FUNÇÕES EM PYTHON - PARTE AVANÇADA

# Função com retorno de múltiplos valores
def operacoes(a, b):
    soma = a + b
    produto = a * b
    diferenca = a - b
    return soma, produto, diferenca  # Retorna uma tupla com múltiplos valores

resultado = operacoes(5, 3)
print("Resultado das operações (soma, produto, diferença):", resultado)
# Saída: (8, 15, 2)

# Função com parâmetros opcionais (valores padrão)
def saudacao(nome, mensagem="Olá"):
    print(f"{mensagem}, {nome}!")

saudacao("João")                  # Saída: Olá, João!
saudacao("Maria", mensagem="Oi")  # Saída: Oi, Maria!

# Função com argumentos arbitrários (*args)
def soma_variavel(*numeros):
    total = 0
    for num in numeros:
        total += num
    return total

print("Soma de vários números:", soma_variavel(1, 2, 3, 4, 5))  # Saída: 15

# Função com argumentos nomeados arbitrários (**kwargs)
def detalhes_pessoa(**info):
    for chave, valor in info.items():
        print(f"{chave}: {valor}")

detalhes_pessoa(nome="João", idade=25, cidade="Madri")

# Função que altera lista passada como argumento (passagem por referência)
def adicionar_elemento(lista, elemento):
    lista.append(elemento)

minha_lista = [1, 2, 3]
adicionar_elemento(minha_lista, 4)
print("Lista após adicionar elemento:", minha_lista)  # Saída: [1, 2, 3, 4]

# Função recursiva
def fatorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fatorial(n-1)

print("Fatorial de 5:", fatorial(5))  # Saída: 120

def area_retangulo(base, altura):
    """
    Calcula a área de um retângulo.

    Args:
        base (float): A base do retângulo.
        altura (float): A altura do retângulo.

    Returns:
        float: A área do retângulo.
    """
    return base * altura

resultado = area_retangulo(5, 3)
print("Área do retângulo:", resultado)  # Saída: 15

print("\nDocumentação da função:")
print(area_retangulo.__doc__)


def soma_variavel(*numeros):
    """
    Soma um número variável de argumentos.
    
    Args:
        *numeros: Valores numéricos a serem somados.
    
    Returns:
        float: Soma dos valores.
    """
    total = 0
    for numero in numeros:
        total += numero
    return total

print(soma_variavel(1, 2, 3))        # Saída: 6
print(soma_variavel(4, 5, 6, 7))     # Saída: 22

# ERROS COMUNS EM PYTHON

# SyntaxError → erro de sintaxe
# O código abaixo causaria SyntaxError:
# def minha_funcao()  # Faltam os dois pontos
#     print("Olá")
# print("Este comentário mostra que SyntaxError ocorre quando a sintaxe está incorreta.")

# NameError → variável ou função não definida
try:
    print(variavel_nao_definida)
except NameError as e:
    print("NameError capturado:", e)

# TypeError → operação com tipos incompatíveis
try:
    resultado = 5 + "10"
except TypeError as e:
    print("TypeError capturado:", e)

# IndexError → índice fora do intervalo
lista = [1, 2, 3]
try:
    print(lista[3])  # Índice 3 não existe
except IndexError as e:
    print("IndexError capturado:", e)

# KeyError → chave inexistente em dicionário
dicionario = {"a": 1, "b": 2}
try:
    print(dicionario["c"])
except KeyError as e:
    print("KeyError capturado:", e)

# ValueError → valor inválido para conversão
try:
    numero = int("abc")
except ValueError as e:
    print("ValueError capturado:", e)

# ZeroDivisionError → divisão por zero
try:
    resultado = 10 / 0
except ZeroDivisionError as e:
    print("ZeroDivisionError capturado:", e)

# Conclusão: uso de try/except ajuda a tratar erros e evitar que o programa quebre

# MANEJO DE EXCEÇÕES EM PYTHON

# Exemplo básico: try / except
try:
    resultado = 10 / 0  # Pode gerar ZeroDivisionError
    print(resultado)
except ZeroDivisionError:
    print("Erro: Divisão por zero")

# Múltiplos blocos except para diferentes exceções
try:
    valor = int("abc")  # Pode gerar ValueError
except ZeroDivisionError:
    print("Erro: Divisão por zero")
except ValueError:
    print("Erro: Valor inválido")

# Bloco finally: executa sempre, independentemente de erro
try:
    arquivo = open("arquivo_inexistente.txt", "r")
    conteudo = arquivo.read()
except FileNotFoundError:
    print("Erro: Arquivo não encontrado")
finally:
    # Verifica se a variável 'arquivo' existe antes de fechar
    try:
        arquivo.close()
    except NameError:
        pass  # Arquivo não foi aberto, nada a fazer
    print("Bloco finally executado: tentativa de fechar o arquivo")

# Bloco else: executa somente se não houver exceção
try:
    numero = int("123")  # Conversão válida
except ValueError:
    print("Erro: valor inválido")
else:
    print("Conversão bem-sucedida, número:", numero)
finally:
    print("Fim do manejo de exceções")

# ------------------------------------------------------------
# Observações importantes
# - Use try/except para capturar erros esperados
# - O bloco else é útil para código que só deve rodar se não houver erro
# - O bloco finally é útil para liberar recursos ou fazer limpeza
# - Sempre trate exceções específicas, evite capturar Exception sem necessidade


# Criando uma exceção personalizada
class MinhaExcecao(Exception):
    """Exceção personalizada para situações específicas"""
    pass

# Função que pode gerar uma exceção personalizada
def verificar_valor(valor):
    if valor < 0:
        raise MinhaExcecao("Valor não pode ser negativo!")
    elif valor == 0:
        raise MinhaExcecao("Valor não pode ser zero!")
    else:
        return f"Valor válido: {valor}"

# try/except para capturar a exceção personalizada
valores = [10, -5, 0, 7]

for v in valores:
    try:
        resultado = verificar_valor(v)
        print(resultado)
    except MinhaExcecao as e:
        print("Exceção capturada:", e)
    finally:
        print("Verificação finalizada para valor:", v)
        print("-" * 40)

# Observações importantes
# - Exceções personalizadas ajudam a lidar com situações específicas do programa
# - A declaração `raise` é usada para gerar a exceção
# - Blocos try/except permitem capturar e tratar essas exceções de forma controlada
# - O bloco finally garante que certas ações sejam sempre executadas

# ENTRADA E SAÍDA DE DADOS EM PYTHON

# Entrada de dados do usuário com input()
nome = input("Insira seu nome: ")
idade = int(input("Insira sua idade: "))  # Conversão para inteiro

if idade >= 18:
    print(f"Olá, {nome}! Você é maior de idade.")
else:
    print(f"Olá, {nome}! Você é menor de idade.")

# Saída de dados com print()
altura = 1.75
peso = 70

# Utilizando f-string para formatar a saída
print(f"Nome: {nome}, Idade: {idade}, Altura: {altura}m, Peso: {peso}kg")

# Manipulação de arquivos

# Escrevendo em um arquivo
with open("exemplo.txt", "w") as arquivo:  # "w" = write
    arquivo.write(f"Nome: {nome}\n")
    arquivo.write(f"Idade: {idade}\n")
    arquivo.write(f"Altura: {altura}\n")
    arquivo.write(f"Peso: {peso}\n")

# Lendo de um arquivo
with open("exemplo.txt", "r") as arquivo:  # "r" = read
    conteudo = arquivo.read()
    print("\nConteúdo do arquivo:")
    print(conteudo)

# Observações importantes:
# - input() sempre retorna string, faça conversões quando necessário
# - use with open() para abrir arquivos, garante fechamento automático
# - modos de abertura de arquivo: "r"=ler, "w"=escrever (sobrescreve), "a"=acrescentar

# LEITURA E ESCRITA DE ARQUIVOS EM PYTHON

# Abrindo arquivos para leitura
try:
    with open("dados.txt", "r") as arquivo:  # "r" = read
        conteudo = arquivo.read()  # Lê todo o conteúdo
        print("Conteúdo completo do arquivo:")
        print(conteudo)
except FileNotFoundError:
    print("Arquivo não encontrado!")

# Lendo linha por linha com readline()
try:
    with open("dados.txt", "r") as arquivo:
        print("\nLendo linha por linha:")
        linha = arquivo.readline()
        while linha:
            print(linha.strip())  # strip() remove quebras de linha
            linha = arquivo.readline()
except FileNotFoundError:
    print("Arquivo não encontrado!")

# Lendo todas as linhas como lista com readlines()
try:
    with open("dados.txt", "r") as arquivo:
        linhas = arquivo.readlines()  # Cada linha vira um item da lista
        print("\nLendo todas as linhas como lista:")
        print(linhas)
except FileNotFoundError:
    print("Arquivo não encontrado!")

# Escrevendo em arquivos
with open("dados.txt", "w") as arquivo:  # "w" = write (sobrescreve)
    arquivo.write("Linha 1: Olá, mundo!\n")
    arquivo.write("Linha 2: Python é divertido!\n")


# Acrescentando dados sem sobrescrever
with open("dados.txt", "a") as arquivo:  # "a" = append (acrescenta)
    arquivo.write("Linha 3: Acrescentando mais uma linha.\n")

# Observações importantes:
# - Sempre prefira usar 'with open' para garantir o fechamento automático do arquivo
# - Modos de abertura de arquivo: "r"=ler, "w"=escrever, "a"=acrescentar
# - Métodos úteis: read(), readline(), readlines(), write()
# - Considere tratar exceções como FileNotFoundError e IOError

# IMPORTAÇÃO E CRIAÇÃO DE MÓDULOS EM PYTHON

# Importando módulos da biblioteca padrão
import math
import random
import datetime

# Funções do módulo math
raiz = math.sqrt(49)  # raiz quadrada
print("Raiz quadrada de 49:", raiz)

potencia = math.pow(2, 3)  # 2 elevado à 3
print("2 elevado à 3:", potencia)

# Funções do módulo random
numero_aleatorio = random.randint(1, 100)
print("Número aleatório entre 1 e 100:", numero_aleatorio)

# Funções do módulo datetime
data_atual = datetime.datetime.now()
print("Data e hora atuais:", data_atual)

# 🔹 Importando funções específicas
from math import ceil, floor

print("Arredondar para cima 4.3:", ceil(4.3))
print("Arredondar para baixo 4.7:", floor(4.7))


# CRIANDO SEU PRÓPRIO MÓDULO

# Suponha que temos um arquivo chamado meu_modulo.py com o seguinte conteúdo:
# 
# def saudacao(nome):
#     return f"Olá, {nome}!"
# 
# def soma(a, b):
#     return a + b

# Podemos importar e usar as funções do módulo criado:

# import meu_modulo
# print(meu_modulo.saudacao("João"))
# print(meu_modulo.soma(5, 7))

# Ou importar funções específicas diretamente:
# from meu_modulo import saudacao, soma
# print(saudacao("Maria"))
# print(soma(10, 20))

# Observações importantes:
# - Módulos ajudam a organizar código e reutilizar funções e classes
# - A biblioteca padrão de Python oferece módulos como math, random, datetime, os, sys, entre outros
# - Sempre que possível, crie seus próprios módulos para separar funcionalidades do seu programa

# ------------------------------------------------------------
# CRIANDO E UTILIZANDO MÓDULOS PERSONALIZADOS
# ------------------------------------------------------------

# 🔹 Exemplo de módulo personalizado: meu_modulo.py
# ---------------------------------
# def saudar(nome):
#     print(f"Olá, {nome}!")
#
# def calcular_soma(a, b):
#     return a + b

# 🔹 Usando o módulo em outro arquivo
import meu_modulo

meu_modulo.saudar("João")  # Olá, João!
resultado = meu_modulo.calcular_soma(5, 3)
print("Resultado da soma:", resultado)  # 8

# 🔹 Importação com alias
import meu_modulo as mm

mm.saudar("Maria")
print("Resultado com alias:", mm.calcular_soma(10, 7))

# 🔹 Importação seletiva de funções
from meu_modulo import saudar, calcular_soma

saudar("Pedro")
print("Resultado da soma importada seletivamente:", calcular_soma(2, 4))


# ORGANIZAÇÃO DO CÓDIGO EM MÓDULOS

# Suponha que temos dois módulos:

# operacoes.py
# def somar(a, b):
#     return a + b
# def subtrair(a, b):
#     return a - b

# utilidades.py
# def imprimir_mensagem(msg):
#     print(msg)
# def obter_nome_usuario():
#     return input("Digite seu nome: ")

# Importando os módulos
import operacoes
import utilidades

# Usando funções do módulo operacoes
resultado_soma = operacoes.somar(5, 3)
resultado_subtracao = operacoes.subtrair(10, 4)

# Usando funções do módulo utilidades
utilidades.imprimir_mensagem(f"O resultado da soma é: {resultado_soma}")
utilidades.imprimir_mensagem(f"O resultado da subtração é: {resultado_subtracao}")

nome_usuario = utilidades.obter_nome_usuario()
utilidades.imprimir_mensagem(f"Olá, {nome_usuario}!")

# Boas práticas:
# - Agrupe funções relacionadas em módulos separados
# - Use nomes claros e descritivos para os módulos
# - Mantenha o código principal limpo, apenas importando e chamando funções
# - Use alias para evitar conflitos de nomes e facilitar a leitura

# ------------------------------------------------------------
# CRIAÇÃO E UTILIZAÇÃO DE PACOTES EM PYTHON
# ------------------------------------------------------------

# Estrutura de um pacote
# meu_pacote/
# ├── __init__.py
# ├── modulo1.py
# └── modulo2.py

# Conteúdo de modulo1.py
# def funcao1():
#     print("Função 1 do módulo 1 executada")

# Conteúdo de modulo2.py
# def funcao2():
#     print("Função 2 do módulo 2 executada")

# Importando módulos do pacote
from meu_pacote import modulo1, modulo2

modulo1.funcao1()  # Função 1 do módulo 1 executada
modulo2.funcao2()  # Função 2 do módulo 2 executada

# Importando com alias
from meu_pacote import modulo1 as m1, modulo2 as m2

m1.funcao1()
m2.funcao2()

# Importação seletiva de funções específicas
from meu_pacote.modulo1 import funcao1
from meu_pacote.modulo2 import funcao2

funcao1()
funcao2()

# Observações importantes:
# - O arquivo __init__.py indica que o diretório deve ser tratado como um pacote
# - Ele pode estar vazio ou conter inicialização do pacote
# - Pacotes ajudam a organizar módulos relacionados em uma estrutura hierárquica
# - A modularização melhora a legibilidade, manutenção e reutilização do código
