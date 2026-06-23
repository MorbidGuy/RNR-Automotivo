# 🚗 RNR Automotivo (Protótipo)

Sistema de gestão automotiva desenvolvido em Python utilizando Streamlit para interface web e Pandas para manipulação de dados.

## 📋 Sobre o Projeto

O RNR Automotivo é um sistema criado para auxiliar no gerenciamento de serviços automotivos, permitindo o controle de:

* Fluxo de caixa
* Tabela de preços
* Registros de serviços
* Controle financeiro
* Gestão operacional da oficina

> Este projeto encontra-se em fase de prototipação e desenvolvimento contínuo.

---

# 🛠 Tecnologias Utilizadas

* Python 3.10+
* Streamlit
* Pandas

---

# 📁 Estrutura do Projeto

```text
RNR Automotivo(PROTOTIPO)/
│
├── app.py
├── fluxo_caixa.csv
├── tabela_precos.csv
├── requirements.txt
├── Iniciar_sistema.bat
└── README.md
```

---

# ⚙️ Requisitos

Antes de iniciar, certifique-se de possuir instalado:

* Python 3.10 ou superior
* Pip
* Git (opcional)

Verificar instalação:

```bash
python --version
pip --version
```

---

# 🚀 Instalação

## 1. Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/RNR-Automotivo.git
```

Entrar na pasta:

```bash
cd RNR-Automotivo
```

---

## 2. Criar ambiente virtual

### Windows

```powershell
python -m venv .venv
```

Ativar:

```powershell
.venv\Scripts\activate
```

### Linux

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## 3. Instalar dependências

```bash
pip install -r requirements.txt
```

Ou manualmente:

```bash
pip install streamlit pandas
```

---

# ▶️ Executando o Sistema

Com o ambiente virtual ativado:

```bash
streamlit run app.py
```

Após iniciar, o navegador abrirá automaticamente.

Caso não abra:

```text
http://localhost:8501
```

---

# 📊 Arquivos de Dados

## fluxo_caixa.csv

Responsável pelo armazenamento das movimentações financeiras do sistema.

Exemplos:

* Entradas
* Saídas
* Saldo
* Histórico financeiro

---

## tabela_precos.csv

Responsável pelo armazenamento dos preços dos serviços realizados.

Exemplos:

* Troca de óleo
* Alinhamento
* Balanceamento
* Serviços mecânicos
* Serviços elétricos

---

# 🔄 Atualização de Dependências

Atualizar todos os pacotes:

```bash
pip install --upgrade -r requirements.txt
```

---

# 🐞 Resolução de Problemas

## Erro: streamlit não reconhecido

Execute:

```bash
pip install streamlit
```

ou

```bash
python -m streamlit run app.py
```

---

## Erro: ModuleNotFoundError

Instale novamente as dependências:

```bash
pip install -r requirements.txt
```

---

## Erro ao abrir CSV

Verifique se os arquivos:

```text
fluxo_caixa.csv
tabela_precos.csv
```

estão na mesma pasta do arquivo:

```text
app.py
```

---

# 🔒 Segurança

Este projeto é destinado para uso interno e prototipação.

Recomendações:

* Não compartilhar dados financeiros reais publicamente.
* Fazer backups periódicos dos arquivos CSV.
* Utilizar controle de versão com Git.

---

# 📌 Roadmap

Funcionalidades planejadas:

* Cadastro de clientes
* Cadastro de veículos
* Controle de estoque
* Ordem de serviço
* Relatórios em PDF
* Dashboard financeiro
* Banco de dados MySQL/PostgreSQL
* Sistema de login
* Controle de permissões

---

# 🤝 Contribuição

1. Faça um Fork do projeto.
2. Crie uma branch para sua funcionalidade.

```bash
git checkout -b minha-feature
```

3. Faça commit das alterações.

```bash
git commit -m "Minha nova funcionalidade"
```

4. Envie para o GitHub.

```bash
git push origin minha-feature
```

5. Abra um Pull Request.

---

# 📄 Licença

Este projeto é distribuído para fins educacionais e de desenvolvimento interno.

---

# 👨‍💻 Desenvolvedor

Desenvolvido por RNR Automotivo.

Caso utilize este projeto, mantenha os devidos créditos ao autor original.
