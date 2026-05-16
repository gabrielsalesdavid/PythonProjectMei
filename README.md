# 📲 PythonProjectMei - Facilitador de Emissão DAS MEI

![Status](https://img.shields.io/badge/Status-Ativo-brightgreen)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red)

## 📋 Sobre o Projeto

**PythonProjectMei** é uma aplicação web desenvolvida em **Python** com **Streamlit** que funciona como um facilitador para microempreendedores individuais (MEI) na emissão do Documento de Arrecadação do Simples Nacional (DAS).

O aplicativo fornece:
- 🌐 Redirecionamento direto ao portal oficial do Governo Federal
- 📝 Guia passo a passo interativo
- 📲 Interface responsiva para desktop e mobile
- 🔒 Segurança e confiabilidade
- 📊 Facilitação do processo de emissão de DAS

---

## 🎯 Funcionalidades Principais

### 1. Interface Intuitiva
- Página inicial clara e objetiva
- Botão de acesso direto ao Simples Nacional
- Navegação estruturada em abas

### 2. Guia Passo a Passo
- 🔑 **Login**: Instruções de autenticação
- 🍔 **Menu Hambúrguer**: Navegação no portal
- 📅 **Período**: Seleção do período para emissão
- 📥 **Download**: Conclusão e download do DAS

### 3. Suporte Seguro
- Links oficiais do Governo Federal
- Instruções claras em cada etapa
- Design focado na experiência do usuário

---

## 📁 Estrutura do Projeto

```
PythonProjectMei/
├── main.py                          # Arquivo principal da aplicação Streamlit
├── requirements.txt                 # Dependências do projeto
├── Docs/
│   ├── Fundamentos/
│   │   └── Python_Fundamentos.md   # Documentação de Fundamentos Python
│   ├── Conceitos/
│   │   └── Python_Conceitos.md     # Documentação de Conceitos Avançados Python
│   └── Testes/
│       ├── Evidencia/
│       │   ├── 1º Execução Comando - PY.jpg
│       │   ├── 2º Pagina de Redirecionamento para o Simples Nacional - PY.jpg
│       │   ├── 3º Simples Nacional - Preenchimento CNPJ - PY.jpg
│       │   ├── 4º Gerador DAS - PY.jpg
│       │   └── 5º Passo a Passo - PY.jpg
│       └── Roteiro_Instrucao_Facil_MEI.pdf
└── .git/                            # Repositório Git
```

---

## 📚 Documentações Geradas

### 1. 📖 Python - Fundamentos (`Docs/Fundamentos/Python_Fundamentos.md`)

Documentação completa sobre os **fundamentos do Python**, ideal para iniciantes:

**Conteúdo:**
- ✅ Introdução ao Python
- ✅ Instalação e Configuração (Windows)
- ✅ Estrutura Básica e Indentação
- ✅ Tipos de Dados (int, float, str, list, tuple, dict, bool)
- ✅ Operadores (aritméticos, atribuição, comparação, lógicos, identidade)
- ✅ Estruturas de Controle (if/elif/else, while, for)
- ✅ Funções (definição, parâmetros padrão, *args, **kwargs)
- ✅ Módulos e Bibliotecas
- ✅ Tratamento de Erros (try/except/finally)
- ✅ Boas Práticas

**Ideal para:**
- Iniciantes em programação
- Aprendizado de sintaxe básica
- Referência rápida de conceitos fundamentais

---

### 2. 🚀 Python - Conceitos Avançados (`Docs/Conceitos/Python_Conceitos.md`)

Documentação aprofundada sobre **conceitos avançados e profissionais** em Python:

**Conteúdo:**
- ✅ Programação Orientada a Objetos (POO)
  - Classes e Objetos
  - Herança e Polimorfismo
  - Encapsulamento
  - Métodos Especiais (Magic Methods)
- ✅ Compreensões (List, Set, Dict Comprehension)
- ✅ Funções Lambda e Operações Funcionais
- ✅ Decoradores (simples e com parâmetros)
- ✅ Geradores (yield, Generator Expressions)
- ✅ Context Managers (with statement)
- ✅ Programação Funcional
- ✅ Trabalhando com Arquivos (JSON, CSV)
- ✅ Testes Unitários (unittest, pytest)
- ✅ Padrões de Design (Singleton, Factory, Observer)

**Ideal para:**
- Desenvolvedores intermediários/avançados
- Desenvolvimento profissional
- Aprendizado de padrões e boas práticas

---

## 🖼️ Evidências de Execução

### Passo 1: Execução do Comando Python
![Execução Comando](Docs/Testes/Evidencia/1º%20Execução%20Comando%20-%20PY.jpg)
*Inicialização da aplicação Streamlit*

### Passo 2: Página de Redirecionamento
![Página Inicial](Docs/Testes/Evidencia/2º%20Pagina%20de%20Redirecionamento%20para%20o%20Simples%20Nacional%20-%20PY.jpg)
*Interface principal com botão de redirecionamento*

### Passo 3: Preenchimento de CNPJ
![CNPJ](Docs/Testes/Evidencia/3º%20Simples%20Nacional%20-%20Preenchimento%20CNPJ%20-%20PY.jpg)
*Formulário do Simples Nacional para inserção de CNPJ*

### Passo 4: Gerador DAS
![Gerador](Docs/Testes/Evidencia/4º%20Gerador%20DAS%20-%20PY.jpg)
*Interface de geração do DAS*

### Passo 5: Passo a Passo Interativo
![Passo a Passo](Docs/Testes/Evidencia/5º%20Passo%20a%20Passo%20-%20PY.jpg)
*Guia interativo com abas de navegação*

---

## 🔧 Instalação e Uso

### Pré-requisitos
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Instalação

1. **Clone o repositório:**
```bash
git clone https://github.com/gabrielsalesdavid/PythonProjectMei.git
cd PythonProjectMei
```

2. **Crie um ambiente virtual (recomendado):**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

3. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

### Executar a Aplicação

```bash
streamlit run main.py
```

A aplicação abrirá no navegador em `http://localhost:8501`

---

## 📦 Dependências

| Pacote | Versão | Descrição |
|--------|--------|-----------|
| **streamlit** | 1.28.0+ | Framework web para data apps |
| **reportlab** | 4.0.4+ | Geração de documentos PDF |

Para instalar/atualizar:
```bash
pip install --upgrade streamlit reportlab
```

---

## 🎓 Recursos Educacionais

Este repositório inclui documentações educacionais completas:

### Para Iniciantes em Python:
→ Consulte `Docs/Fundamentos/Python_Fundamentos.md`
- Aprenda sintaxe básica
- Entenda tipos de dados
- Domine estruturas de controle
- Crie suas primeiras funções

### Para Desenvolvedores Experientes:
→ Consulte `Docs/Conceitos/Python_Conceitos.md`
- POO avançada
- Padrões de design
- Programação funcional
- Otimização e boas práticas

---

## 📊 Tecnologias Utilizadas

- **Linguagem**: Python 3.8+
- **Framework Web**: Streamlit
- **Geração PDF**: ReportLab
- **Versionamento**: Git
- **Hospedagem**: GitHub

---

## 🌐 Links Importantes

- 🔗 [Portal Simples Nacional](https://www8.receita.fazenda.gov.br/SimplesNacional/Aplicacoes/ATSPO/pgmei.app/Identificacao)
- 📚 [Documentação Streamlit](https://docs.streamlit.io/)
- 🐍 [Documentação Python](https://docs.python.org/3/)
- 📖 [ReportLab Documentation](https://www.reportlab.com/)

---

## 💡 Exemplos de Uso

### Executar a Aplicação
```bash
cd PythonProjectMei
streamlit run main.py
```

### Consultar Documentação Offline
Todos os arquivos markdown podem ser abertos em qualquer editor de texto ou visualizador markdown:
- `Docs/Fundamentos/Python_Fundamentos.md`
- `Docs/Conceitos/Python_Conceitos.md`

---

## 🤝 Contribuição

Contribuições são bem-vindas! Para contribuir:

1. Faça um Fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

---

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

---

## 👤 Autor

**Gabriel Sales David**
- GitHub: [@gabrielsalesdavid](https://github.com/gabrielsalesdavid)
- Repositório: [PythonProjectMei](https://github.com/gabrielsalesdavid/PythonProjectMei)

---

## ⚙️ Versão

- **Versão Atual**: 1.0.0
- **Data da Última Atualização**: 16 de maio de 2026
- **Status**: ✅ Ativo e em desenvolvimento

---

## 📞 Suporte

Para dúvidas ou sugestões:
- 📧 Abra uma issue no GitHub
- 💬 Consulte a documentação fornecida

---

## 🎉 Roadmap Futuro

- [ ] Adição de mais funcionalidades de guia
- [ ] Integração com API de cálculo automático de DAS
- [ ] Versão em outras línguas
- [ ] Testes automatizados
- [ ] Deploy na nuvem (Heroku/AWS)
- [ ] Melhorias UI/UX

---

**Desenvolvido com ❤️ em Python | Última atualização: 16/05/2026**
