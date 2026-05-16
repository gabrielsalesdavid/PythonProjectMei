# 🎯 Python - Documentação de Conceitos Avançados

## Índice
1. [Programação Orientada a Objetos](#programação-orientada-a-objetos)
2. [Compreensões de Lista](#compreensões-de-lista)
3. [Funções Lambda](#funções-lambda)
4. [Decoradores](#decoradores)
5. [Geradores](#geradores)
6. [Context Managers](#context-managers)
7. [Programação Funcional](#programação-funcional)
8. [Trabalhando com Arquivos](#trabalhando-com-arquivos)
9. [Testes Unitários](#testes-unitários)
10. [Padrões de Design](#padrões-de-design)

---

## Programação Orientada a Objetos

A POO organiza código em **classes** e **objetos**, promovendo reutilização e manutenção.

### Classes e Objetos
```python
class Pessoa:
    """Classe que representa uma pessoa."""
    
    def __init__(self, nome, idade):
        """Construtor - chamado ao criar um novo objeto."""
        self.nome = nome
        self.idade = idade
    
    def apresentar(self):
        """Método de instância."""
        return f"Olá, meu nome é {self.nome} e tenho {self.idade} anos"
    
    def fazer_aniversario(self):
        """Incrementa a idade."""
        self.idade += 1

# Criando objetos
pessoa1 = Pessoa("João", 25)
pessoa2 = Pessoa("Maria", 30)

print(pessoa1.apresentar())  # Olá, meu nome é João e tenho 25 anos
pessoa1.fazer_aniversario()
print(pessoa1.idade)  # 26
```

### Atributos de Classe
```python
class Veiculo:
    """Classe para representar veículos."""
    
    quantidade_total = 0  # Atributo de classe (compartilhado por todos)
    
    def __init__(self, marca, modelo):
        self.marca = marca  # Atributo de instância
        self.modelo = modelo
        Veiculo.quantidade_total += 1
    
    @classmethod
    def total_criados(cls):
        """Método de classe - acessa atributos de classe."""
        return f"Total de veículos criados: {cls.quantidade_total}"

carro1 = Veiculo("Toyota", "Corolla")
carro2 = Veiculo("Honda", "Civic")
print(Veiculo.total_criados())  # Total de veículos criados: 2
```

### Herança
```python
class Animal:
    """Classe base (super classe)."""
    
    def __init__(self, nome):
        self.nome = nome
    
    def fazer_som(self):
        return "Som genérico"

class Cachorro(Animal):
    """Classe derivada (sub classe)."""
    
    def fazer_som(self):
        return "Au au!"

class Gato(Animal):
    def fazer_som(self):
        return "Miau!"

# Usando
rex = Cachorro("Rex")
print(rex.fazer_som())  # Au au!

miau = Gato("Miau")
print(miau.fazer_som())  # Miau!
```

### Polimorfismo
```python
def fazer_animal_falar(animal):
    """Função que funciona com qualquer animal."""
    print(f"{animal.nome} faz: {animal.fazer_som()}")

fazer_animal_falar(rex)    # Rex faz: Au au!
fazer_animal_falar(miau)   # Miau faz: Miau!
```

### Encapsulamento
```python
class ContaBancaria:
    """Demonstra encapsulamento com underscore."""
    
    def __init__(self, titular, saldo):
        self.titular = titular
        self._saldo = saldo  # Privado por convenção
        self.__pin = "1234"  # Muito privado (name mangling)
    
    def depositar(self, valor):
        """Método público para acessar atributo privado."""
        if valor > 0:
            self._saldo += valor
            return f"Depósito de R${valor:.2f} realizado"
        return "Valor inválido"
    
    def sacar(self, valor):
        if valor <= self._saldo:
            self._saldo -= valor
            return f"Saque de R${valor:.2f} realizado"
        return "Saldo insuficiente"
    
    @property
    def saldo(self):
        """Propriedade - parece atributo, mas é um método."""
        return self._saldo

# Usando
conta = ContaBancaria("João", 1000)
print(conta.saldo)  # 1000
conta.depositar(500)
print(conta.saldo)  # 1500
```

### Métodos Especiais (Magic Methods)
```python
class Livro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
    
    def __str__(self):
        """Representação legível do objeto."""
        return f"{self.titulo} por {self.autor}"
    
    def __repr__(self):
        """Representação técnica do objeto."""
        return f"Livro('{self.titulo}', '{self.autor}', {self.paginas})"
    
    def __len__(self):
        """Permite usar len() no objeto."""
        return self.paginas
    
    def __eq__(self, outro):
        """Comparação de igualdade."""
        return self.titulo == outro.titulo and self.autor == outro.autor
    
    def __lt__(self, outro):
        """Comparação menor que (para sorting)."""
        return self.paginas < outro.paginas
    
    def __add__(self, outro):
        """Suporta operador + ."""
        return self.paginas + outro.paginas

# Usando
livro1 = Livro("1984", "George Orwell", 328)
livro2 = Livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry", 96)

print(livro1)           # 1984 por George Orwell
print(len(livro1))      # 328
print(livro1 > livro2)  # True (328 > 96)
```

---

## Compreensões de Lista

Sintaxe concisa para criar listas.

### List Comprehension
```python
# ✅ Forma concisa
pares = [x for x in range(10) if x % 2 == 0]
# [0, 2, 4, 6, 8]

# ❌ Forma verbose (equivalente)
pares = []
for x in range(10):
    if x % 2 == 0:
        pares.append(x)

# Transformando valores
quadrados = [x**2 for x in range(5)]
# [0, 1, 4, 9, 16]

# String
maiusculas = [letra.upper() for letra in "python"]
# ['P', 'Y', 'T', 'H', 'O', 'N']

# Condições múltiplas
numeros = [x for x in range(20) if x % 2 == 0 if x % 3 == 0]
# [0, 6, 12, 18]
```

### Set Comprehension
```python
# Cria um conjunto (sem duplicatas)
unicos = {x % 5 for x in range(20)}
# {0, 1, 2, 3, 4}

letras = {letra for palavra in ["python", "java", "go"] for letra in palavra}
# {'p', 'y', 't', 'h', 'o', 'n', 'j', 'a', 'v', 'g'}
```

### Dict Comprehension
```python
# Criar dicionário
quadrados = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Inverter dicionário
original = {"a": 1, "b": 2, "c": 3}
invertido = {v: k for k, v in original.items()}
# {1: 'a', 2: 'b', 3: 'c'}

# Filtrar
pares_quad = {x: x**2 for x in range(10) if x % 2 == 0}
# {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}
```

---

## Funções Lambda

Funções anônimas pequenas, definidas em uma linha.

### Sintaxe Básica
```python
# lambda argumentos: expressão

quadrado = lambda x: x ** 2
print(quadrado(5))  # 25

soma = lambda x, y: x + y
print(soma(3, 4))  # 7

# Valor padrão
saudacao = lambda nome="Visitante": f"Olá, {nome}!"
print(saudacao())  # Olá, Visitante!
```

### Usando com Map, Filter, Reduce
```python
numeros = [1, 2, 3, 4, 5]

# map() - aplica função a cada elemento
dobrados = list(map(lambda x: x * 2, numeros))
# [2, 4, 6, 8, 10]

# filter() - filtra elementos
pares = list(filter(lambda x: x % 2 == 0, numeros))
# [2, 4]

# reduce() - acumula valores
from functools import reduce
produto = reduce(lambda x, y: x * y, numeros)
# 120 (1 * 2 * 3 * 4 * 5)
```

### Lambda com Sorted
```python
pessoas = [
    {"nome": "João", "idade": 25},
    {"nome": "Maria", "idade": 20},
    {"nome": "Pedro", "idade": 30}
]

# Ordenar por idade
por_idade = sorted(pessoas, key=lambda p: p["idade"])

# Ordenar em reverso
decrescente = sorted(numeros, key=lambda x: x, reverse=True)
```

---

## Decoradores

Funções que modificam comportamento de outras funções.

### Decoradores Simples
```python
def meu_decorador(funcao):
    def wrapper(*args, **kwargs):
        print("Algo antes da função")
        resultado = funcao(*args, **kwargs)
        print("Algo depois da função")
        return resultado
    return wrapper

@meu_decorador
def saudar(nome):
    print(f"Olá, {nome}!")
    return f"Saudou {nome}"

saudar("João")
# Output:
# Algo antes da função
# Olá, João!
# Algo depois da função
```

### Decorador com Parâmetros
```python
def repetir(vezes):
    def decorador(funcao):
        def wrapper(*args, **kwargs):
            for _ in range(vezes):
                resultado = funcao(*args, **kwargs)
            return resultado
        return wrapper
    return decorador

@repetir(3)
def dizer(mensagem):
    print(mensagem)

dizer("Oi")
# Output:
# Oi
# Oi
# Oi
```

### Decoradores Úteis
```python
import time
from functools import wraps

# Medir tempo de execução
def cronometro(funcao):
    @wraps(funcao)
    def wrapper(*args, **kwargs):
        inicio = time.time()
        resultado = funcao(*args, **kwargs)
        fim = time.time()
        print(f"Tempo: {fim - inicio:.2f} segundos")
        return resultado
    return wrapper

@cronometro
def operacao_lenta():
    time.sleep(2)
    return "Pronto!"

operacao_lenta()
# Tempo: 2.00 segundos
```

---

## Geradores

Produzem valores sob demanda, economizando memória.

### Geradores Básicos
```python
# Função geradora
def contar(maximo):
    numero = 0
    while numero <= maximo:
        yield numero  # Pausa e retorna valor
        numero += 1

# Usar gerador
for num in contar(3):
    print(num)
# Output: 0, 1, 2, 3

# Chamar next() manualmente
gerador = contar(2)
print(next(gerador))  # 0
print(next(gerador))  # 1
print(next(gerador))  # 2
# print(next(gerador))  # StopIteration
```

### Generator Expressions
```python
# Sintaxe similar a list comprehension, mas com parênteses
gen = (x**2 for x in range(5))
print(next(gen))  # 0
print(next(gen))  # 1
print(next(gen))  # 4

# Economiza memória
lista_grande = [x for x in range(1000000)]  # Cria tudo na memória
gen_grande = (x for x in range(1000000))    # Cria sob demanda
```

### Yields Múltiplos
```python
def fibonacci(limite):
    a, b = 0, 1
    while a <= limite:
        yield a
        a, b = b, a + b

# Usar
for num in fibonacci(100):
    print(num)
# Output: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89
```

---

## Context Managers

Gerenciam recursos com segurança (arquivos, conexões, locks).

### With Statement
```python
# ✅ BOM - Arquivo fecha automaticamente
with open("dados.txt", "r") as arquivo:
    conteudo = arquivo.read()
    print(conteudo)
# Arquivo está fechado aqui

# ❌ RUIM - Pode não fechar se erro ocorrer
arquivo = open("dados.txt", "r")
conteudo = arquivo.read()
arquivo.close()
```

### Criando Context Manager
```python
class GerenciadorRecurso:
    def __init__(self, nome):
        self.nome = nome
    
    def __enter__(self):
        """Chamado ao entrar no bloco with."""
        print(f"Adquirindo recurso: {self.nome}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Chamado ao sair do bloco with."""
        print(f"Liberando recurso: {self.nome}")
        return False  # Propagar exceções

# Usar
with GerenciadorRecurso("Banco de Dados") as recurso:
    print(f"Usando {recurso.nome}")

# Output:
# Adquirindo recurso: Banco de Dados
# Usando Banco de Dados
# Liberando recurso: Banco de Dados
```

### contextlib
```python
from contextlib import contextmanager

@contextmanager
def meu_contexto():
    print("Setup")
    try:
        yield  # Controle volta para o bloco with
    finally:
        print("Cleanup")

with meu_contexto():
    print("Fazendo algo")

# Output:
# Setup
# Fazendo algo
# Cleanup
```

---

## Programação Funcional

Paradigma baseado em funções puras e imutabilidade.

### Funções Puras
```python
# ✅ Função pura - mesmo input sempre gera mesmo output
def quadrado(x):
    return x ** 2

print(quadrado(5))  # 25
print(quadrado(5))  # 25

# ❌ Função impura - depende de estado externo
contador = 0
def incrementar():
    global contador
    contador += 1
    return contador

print(incrementar())  # 1
print(incrementar())  # 2 (diferente!)
```

### Higher-Order Functions
```python
# Função que retorna função
def multiplicador(fator):
    def multiplicar(numero):
        return numero * fator
    return multiplicar

dobro = multiplicador(2)
triplo = multiplicador(3)

print(dobro(5))    # 10
print(triplo(5))   # 15

# Função que recebe função
def aplicar_operacao(x, y, operacao):
    return operacao(x, y)

soma = lambda a, b: a + b
subtracao = lambda a, b: a - b

print(aplicar_operacao(10, 3, soma))        # 13
print(aplicar_operacao(10, 3, subtracao))   # 7
```

### Composição de Funções
```python
# Composição manual
def compor(*funcoes):
    def composicao(argumento):
        resultado = argumento
        for f in reversed(funcoes):
            resultado = f(resultado)
        return resultado
    return composicao

dobrar = lambda x: x * 2
elevar = lambda x: x ** 2
somar_um = lambda x: x + 1

pipeline = compor(elevar, dobrar, somar_um)
# Executa: somar_um -> dobrar -> elevar
print(pipeline(3))  # ((3 + 1) * 2)^2 = 256
```

---

## Trabalhando com Arquivos

### Leitura de Arquivos
```python
# Ler arquivo inteiro
with open("dados.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()
    print(conteudo)

# Ler linha por linha
with open("dados.txt", "r") as arquivo:
    for linha in arquivo:
        print(linha.strip())

# Ler todas as linhas em lista
with open("dados.txt", "r") as arquivo:
    linhas = arquivo.readlines()

# Ler uma linha
with open("dados.txt", "r") as arquivo:
    primeira_linha = arquivo.readline()
```

### Escrita de Arquivos
```python
# Escrever (sobrescreve arquivo)
with open("saida.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Primeira linha\n")
    arquivo.write("Segunda linha\n")

# Escrever múltiplas linhas
linhas = ["Linha 1\n", "Linha 2\n", "Linha 3\n"]
with open("saida.txt", "w") as arquivo:
    arquivo.writelines(linhas)

# Adicionar ao final (append)
with open("saida.txt", "a") as arquivo:
    arquivo.write("Nova linha\n")
```

### Trabalhando com JSON
```python
import json

# Dicionário para JSON (escrever)
dados = {
    "nome": "João",
    "idade": 25,
    "cidades": ["São Paulo", "Rio de Janeiro"]
}

with open("dados.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, indent=2, ensure_ascii=False)

# JSON para dicionário (ler)
with open("dados.json", "r", encoding="utf-8") as arquivo:
    dados_lidos = json.load(arquivo)
    print(dados_lidos["nome"])  # João

# String JSON
json_string = json.dumps(dados, indent=2)
dados_dict = json.loads(json_string)
```

### Trabalhando com CSV
```python
import csv

# Escrever CSV
dados = [
    ["Nome", "Idade", "Cidade"],
    ["João", 25, "São Paulo"],
    ["Maria", 30, "Rio de Janeiro"]
]

with open("pessoas.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerows(dados)

# Ler CSV
with open("pessoas.csv", "r", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo)
    for linha in leitor:
        print(linha)

# Ler como dicionário
with open("pessoas.csv", "r", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        print(linha["Nome"], linha["Idade"])
```

---

## Testes Unitários

Garantem qualidade do código através de testes automatizados.

### Unittest
```python
import unittest

class Calculadora:
    def soma(self, a, b):
        return a + b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Divisor não pode ser zero")
        return a / b

class TestCalculadora(unittest.TestCase):
    def setUp(self):
        """Executado antes de cada teste."""
        self.calc = Calculadora()
    
    def test_soma(self):
        """Testa adição."""
        resultado = self.calc.soma(2, 3)
        self.assertEqual(resultado, 5)
    
    def test_soma_negativa(self):
        resultado = self.calc.soma(-2, 3)
        self.assertEqual(resultado, 1)
    
    def test_divide(self):
        resultado = self.calc.divide(10, 2)
        self.assertEqual(resultado, 5)
    
    def test_divide_por_zero(self):
        """Testa se exceção é levantada."""
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)

if __name__ == "__main__":
    unittest.main()
```

### Pytest
```python
# Instalar: pip install pytest

def soma(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ValueError("Divisor não pode ser zero")
    return a / b

# Testes (arquivo test_calculadora.py)
def test_soma():
    assert soma(2, 3) == 5

def test_soma_negativa():
    assert soma(-2, 3) == 1

def test_divide():
    assert divide(10, 2) == 5

def test_divide_por_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
```

Executar:
```bash
pytest test_calculadora.py -v
```

---

## Padrões de Design

Soluções reutilizáveis para problemas comuns.

### Singleton
```python
class Banco:
    _instancia = None
    
    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.saldo = 0
        return cls._instancia

banco1 = Banco()
banco2 = Banco()
banco1.saldo = 1000

print(banco2.saldo)  # 1000
print(banco1 is banco2)  # True
```

### Factory
```python
class Animal:
    def fazer_som(self):
        pass

class Cachorro(Animal):
    def fazer_som(self):
        return "Au au!"

class Gato(Animal):
    def fazer_som(self):
        return "Miau!"

class AnimalFactory:
    @staticmethod
    def criar(tipo):
        if tipo == "cachorro":
            return Cachorro()
        elif tipo == "gato":
            return Gato()
        return None

# Usar
animal = AnimalFactory.criar("cachorro")
print(animal.fazer_som())  # Au au!
```

### Observer
```python
class Observavel:
    def __init__(self):
        self._observadores = []
    
    def adicionar_observador(self, observador):
        self._observadores.append(observador)
    
    def notificar(self, mensagem):
        for obs in self._observadores:
            obs.atualizar(mensagem)

class Observador:
    def __init__(self, nome):
        self.nome = nome
    
    def atualizar(self, mensagem):
        print(f"{self.nome} recebeu: {mensagem}")

# Usar
botao = Observavel()
obs1 = Observador("Observer 1")
obs2 = Observador("Observer 2")

botao.adicionar_observador(obs1)
botao.adicionar_observador(obs2)

botao.notificar("Clique!")
# Observer 1 recebeu: Clique!
# Observer 2 recebeu: Clique!
```

---

## Conclusão

Os conceitos avançados em Python permitem:
- Escrever código mais limpo e manutenível
- Criar estruturas de dados complexas
- Aproveitar padrões de design consagrados
- Desenvolver aplicações profissionais e escaláveis

Domine estes conceitos e você dominará Python! 🎓
