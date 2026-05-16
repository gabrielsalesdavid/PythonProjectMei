# 📚 Python - Documentação de Fundamentos

## Índice
1. [Introdução ao Python](#introdução-ao-python)
2. [Instalação e Configuração](#instalação-e-configuração)
3. [Estrutura Básica](#estrutura-básica)
4. [Tipos de Dados](#tipos-de-dados)
5. [Operadores](#operadores)
6. [Estruturas de Controle](#estruturas-de-controle)
7. [Funções](#funções)
8. [Módulos e Bibliotecas](#módulos-e-bibliotecas)
9. [Tratamento de Erros](#tratamento-de-erros)
10. [Boas Práticas](#boas-práticas)

---

## Introdução ao Python

Python é uma linguagem de programação de alto nível, interpretada e dinamicamente tipada, criada por Guido van Rossum em 1991. É conhecida por sua sintaxe clara e legível, tornando-a ideal para iniciantes e experts.

### Características principais:
- **Simples e legível**: Sintaxe intuitiva e fácil de aprender
- **Interpretada**: Código executado linha por linha
- **Dinâmica**: Tipos são determinados em tempo de execução
- **Multiplataforma**: Funciona em Windows, Linux, macOS
- **Versátil**: Usada em web, ciência de dados, automação, IA, e muito mais

---

## Instalação e Configuração

### Windows
1. Acesse [python.org](https://www.python.org/downloads)
2. Baixe a versão mais recente
3. Execute o instalador
4. **Importante**: Marque "Add Python to PATH"
5. Clique em "Install Now"

### Verificar Instalação
```bash
python --version
```

### Ambiente Virtual (Recomendado)
```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente (Windows)
venv\Scripts\activate

# Desativar
deactivate
```

---

## Estrutura Básica

### Primeiro Programa
```python
# Comentário de linha única

"""
Comentário de múltiplas linhas
Pode ocupar várias linhas
"""

print("Olá, Python!")  # Saída: Olá, Python!
```

### Indentação
Python usa indentação para definir blocos de código:
```python
if True:
    print("Dentro do bloco")
    print("Ainda dentro")
print("Fora do bloco")
```

---

## Tipos de Dados

### 1. Números
```python
# Inteiros
idade = 25
print(type(idade))  # <class 'int'>

# Ponto Flutuante
altura = 1.75
print(type(altura))  # <class 'float'>

# Operações
resultado = 10 + 5
resultado = 10 - 3
resultado = 10 * 2
resultado = 10 / 3      # Divisão (resultado float)
resultado = 10 // 3     # Divisão inteira
resultado = 10 % 3      # Resto
resultado = 2 ** 3      # Potência
```

### 2. Strings
```python
# Formas de criar strings
nome = "João"
mensagem = 'Hello World'
paragrafo = """Texto em múltiplas
linhas"""

# Concatenação
mensagem = "Olá " + nome  # "Olá João"

# F-strings (Python 3.6+)
mensagem = f"Olá {nome}, você tem 25 anos"

# Métodos úteis
texto = "Python"
texto.lower()           # "python"
texto.upper()           # "PYTHON"
texto.replace("o", "0") # "Pyth0n"
"Python".startswith("Py")  # True
"Python".endswith("on")    # True
```

### 3. Listas
```python
# Criar lista
frutas = ["maçã", "banana", "laranja"]
numeros = [1, 2, 3, 4, 5]
mista = [1, "texto", 3.14, True]

# Acessar elementos
primeiro = frutas[0]    # "maçã"
ultimo = frutas[-1]     # "laranja"

# Adicionar elementos
frutas.append("morango")
frutas.insert(1, "uva")

# Remover elementos
frutas.remove("banana")
frutas.pop(0)

# Comprimento
len(frutas)  # 5

# Iteração
for fruta in frutas:
    print(fruta)
```

### 4. Tuplas (Imutáveis)
```python
coordenadas = (10, 20)
ponto = (1, 2, 3)

# Acessar
x = coordenadas[0]  # 10

# Desempacotamento
x, y = coordenadas  # x=10, y=20

# Tuplas não podem ser modificadas
# coordenadas[0] = 5  # Erro!
```

### 5. Dicionários
```python
# Criar dicionário
pessoa = {
    "nome": "João",
    "idade": 25,
    "cidade": "São Paulo"
}

# Acessar valores
nome = pessoa["nome"]  # "João"
nome = pessoa.get("nome")  # Método alternativo

# Adicionar/Modificar
pessoa["email"] = "joao@email.com"
pessoa["idade"] = 26

# Remover
del pessoa["email"]
pessoa.pop("cidade")

# Chaves e valores
chaves = pessoa.keys()
valores = pessoa.values()

# Iteração
for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")
```

### 6. Booleanos
```python
verdadeiro = True
falso = False

# Operadores lógicos
resultado = True and False  # False
resultado = True or False   # True
resultado = not True        # False

# Comparações
5 > 3       # True
5 == 5      # True
5 != 3      # True
5 >= 5      # True
```

---

## Operadores

### Aritméticos
```python
a, b = 10, 3
a + b   # 13
a - b   # 7
a * b   # 30
a / b   # 3.333...
a // b  # 3
a % b   # 1
a ** b  # 1000
```

### Atribuição
```python
x = 5
x += 3  # x = 8
x -= 2  # x = 6
x *= 2  # x = 12
x /= 3  # x = 4.0
x //= 2 # x = 2.0
```

### Comparação
```python
5 > 3       # True
5 < 3       # False
5 == 5      # True
5 != 3      # True
5 >= 5      # True
5 <= 4      # False
```

### Lógicos
```python
True and True    # True
True and False   # False
True or False    # True
not True         # False
```

### Identidade
```python
x = [1, 2, 3]
y = [1, 2, 3]
x == y           # True (mesmo conteúdo)
x is y           # False (objetos diferentes)

x = y
x is y           # True (mesmo objeto)
```

---

## Estruturas de Controle

### If, Elif, Else
```python
idade = 20

if idade < 13:
    print("Criança")
elif idade < 18:
    print("Adolescente")
elif idade < 60:
    print("Adulto")
else:
    print("Idoso")
```

### Ternário
```python
status = "Maior de idade" if idade >= 18 else "Menor de idade"
```

### While
```python
contador = 0
while contador < 5:
    print(contador)
    contador += 1

# break e continue
while True:
    usuario = input("Digite 'sair' para parar: ")
    if usuario == "sair":
        break
    if usuario == "pular":
        continue
    print(f"Você digitou: {usuario}")
```

### For
```python
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

for i in range(1, 6):
    print(i)  # 1, 2, 3, 4, 5

for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8

# Iteração sobre listas
frutas = ["maçã", "banana", "laranja"]
for fruta in frutas:
    print(fruta)

# Enumerate (índice + valor)
for indice, fruta in enumerate(frutas):
    print(f"{indice}: {fruta}")
```

---

## Funções

### Definição Básica
```python
def saudar(nome):
    return f"Olá, {nome}!"

resultado = saudar("João")  # "Olá, João!"
```

### Parâmetros Padrão
```python
def saudar(nome="Visitante"):
    return f"Olá, {nome}!"

saudar()          # "Olá, Visitante!"
saudar("Maria")   # "Olá, Maria!"
```

### Múltiplos Argumentos
```python
def somar(*numeros):
    total = 0
    for numero in numeros:
        total += numero
    return total

somar(1, 2, 3)      # 6
somar(1, 2, 3, 4)   # 10

# Argumentos nomeados
def criar_perfil(nome, idade, cidade="São Paulo"):
    return f"{nome}, {idade} anos, {cidade}"

criar_perfil("João", 25)
criar_perfil("Maria", 30, "Rio de Janeiro")

# **kwargs (dicionário de argumentos)
def informacoes(**dados):
    for chave, valor in dados.items():
        print(f"{chave}: {valor}")

informacoes(nome="João", idade=25, cidade="SP")
```

### Documentação (Docstring)
```python
def calcular_imc(peso, altura):
    """
    Calcula o Índice de Massa Corporal (IMC).
    
    Args:
        peso (float): Peso em quilogramas
        altura (float): Altura em metros
    
    Returns:
        float: O valor do IMC
    
    Example:
        >>> calcular_imc(70, 1.75)
        22.857...
    """
    return peso / (altura ** 2)
```

---

## Módulos e Bibliotecas

### Módulos Embutidos
```python
import math
print(math.sqrt(16))  # 4.0
print(math.pi)        # 3.14159...

import random
numero = random.randint(1, 10)  # Número aleatório entre 1 e 10

import datetime
agora = datetime.datetime.now()
print(agora)

from datetime import date
hoje = date.today()
```

### Importações
```python
# Importar módulo completo
import math
resultado = math.sqrt(16)

# Importar função específica
from math import sqrt
resultado = sqrt(16)

# Importar com alias
import numpy as np
array = np.array([1, 2, 3])

# Importar tudo
from math import *  # Não recomendado
```

### Instalando Bibliotecas (pip)
```bash
# Instalar pacote
pip install numpy

# Instalar versão específica
pip install numpy==1.21.0

# Instalar múltiplos pacotes
pip install numpy pandas matplotlib

# Desinstalar
pip uninstall numpy

# Ver pacotes instalados
pip list

# Criar arquivo de dependências
pip freeze > requirements.txt

# Instalar de arquivo
pip install -r requirements.txt
```

---

## Tratamento de Erros

### Try, Except, Finally
```python
try:
    numero = int("abc")  # Erro!
except ValueError:
    print("Por favor, digite um número válido")
except ZeroDivisionError:
    print("Não é possível dividir por zero")
except Exception as e:
    print(f"Erro inesperado: {e}")
finally:
    print("Este código sempre é executado")
```

### Raising Exceptions
```python
def dividir(a, b):
    if b == 0:
        raise ValueError("O divisor não pode ser zero!")
    return a / b

try:
    resultado = dividir(10, 0)
except ValueError as erro:
    print(f"Erro: {erro}")
```

### Tipos de Exceções Comuns
```python
ValueError          # Valor incorreto
TypeError           # Tipo incorreto
ZeroDivisionError   # Divisão por zero
FileNotFoundError   # Arquivo não encontrado
KeyError            # Chave não encontrada em dicionário
IndexError          # Índice fora do intervalo
AttributeError      # Atributo não encontrado
ImportError         # Módulo não encontrado
```

---

## Boas Práticas

### 1. Nomeação
```python
# ✅ BOM
usuario_idade = 25
nome_arquivo = "dados.txt"
CONSTANTE_PI = 3.14159

# ❌ RUIM
i = 25
f = "dados.txt"
pi = 3.14159  # parece variável
```

### 2. Comentários Úteis
```python
# ✅ BOM
# Calcula o IMC baseado em peso e altura
imc = peso / (altura ** 2)

# ❌ RUIM
# Incrementa x
x = x + 1
```

### 3. Funções Pequenas e Focadas
```python
# ✅ BOM
def validar_email(email):
    return "@" in email and "." in email

# ❌ RUIM (faz várias coisas)
def processar_usuario(nome, email, idade):
    validacao = email.count("@") == 1
    if validacao:
        print(f"{nome} é válido")
    # ... mais lógica
```

### 4. DRY (Don't Repeat Yourself)
```python
# ✅ BOM - Reutilizar funções
def saudar(nome):
    return f"Bem-vindo, {nome}!"

mensagem1 = saudar("João")
mensagem2 = saudar("Maria")

# ❌ RUIM - Código repetido
mensagem1 = "Bem-vindo, João!"
mensagem2 = "Bem-vindo, Maria!"
```

### 5. Docstrings
```python
def calcular_desconto(preco, percentual):
    """
    Calcula o desconto de um produto.
    
    Args:
        preco (float): Preço original
        percentual (float): Percentual de desconto (0-100)
    
    Returns:
        float: Preço com desconto
    """
    return preco * (1 - percentual / 100)
```

### 6. Versionamento com Pip
```bash
# Criar arquivo requirements.txt
pip freeze > requirements.txt

# Conteúdo típico
streamlit==1.28.0
reportlab==4.0.4
```

---

## Conclusão

Este documento cobre os fundamentos essenciais de Python. Com esses conhecimentos, você está pronto para:
- Escrever scripts Python básicos
- Trabalhar com estruturas de dados
- Criar funções reutilizáveis
- Usar bibliotecas populares
- Tratate erros adequadamente

Para aprofundamento, explore os conceitos avançados na documentação de Conceitos.
