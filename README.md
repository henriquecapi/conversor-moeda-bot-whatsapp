# 🤖 Conversor de Moedas - WhatsApp Bot

Um bot inteligente que envia cotações de criptomoedas para WhatsApp em tempo real, utilizando a API do AwesomeAPI para conversão de moedas e CallMeBot para envio de mensagens.

## 📋 Sobre o Projeto

Este sistema automatiza o envio de cotações de criptomoedas (como Bitcoin) para um número de WhatsApp específico, convertendo valores entre diferentes moedas (BTC para BRL, USD, etc). É perfeito para acompanhar variações de preço automaticamente.

### ✨ Funcionalidades

- ✅ Conversão de moedas em tempo real
- ✅ Suporte a múltiplas moedas (BTC, ETH, etc)
- ✅ Envio automático de mensagens via WhatsApp
- ✅ Integração com APIs externas
- ✅ Formatação automática de valores monetários

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Versão | Descrição |
|-----------|--------|-----------|
| **Python** | 3.8+ | Linguagem principal |
| **requests** | 2.32.5 | Cliente HTTP para requisições |
| **python-dotenv** | 1.2.1 | Gerenciamento de variáveis de ambiente |
| **certifi** | 2026.1.4 | Certificados SSL |

### APIs Externas

- **AwesomeAPI**: Para cotações de moedas em tempo real
- **CallMeBot**: Para envio de mensagens WhatsApp

---

## 📁 Estrutura do Projeto

```
conversor-moeda-bot-whatsapp/
├── main.py                          # Script principal
├── requirements.txt                 # Dependências do projeto
├── README.md                        # Este arquivo
├── .gitignore                       # Arquivos ignorados pelo Git
│
└── clients/                         # Módulo com serviços
    ├── __init__.py                  # Inicializador do pacote
    ├── conversor_service.py         # Serviço de conversão de moedas
    └── callmebot_service.py         # Serviço de envio WhatsApp
```

---

## 🚀 Instalação

### 📋 Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- pip (normalmente vem com Python)

### 1️⃣ Clone ou Baixe o Projeto

```bash
# Se estiver usando Git
git clone <url-do-repositorio>
cd conversor-moeda-bot-whatsapp

# Ou navegue até a pasta do projeto
cd C:\Projetos\conversor-moeda-bot-whatsapp
```

### 2️⃣ Crie um Ambiente Virtual (RECOMENDADO ⭐)

Um ambiente virtual isolado é a melhor prática para evitar conflitos de dependências:

#### No Windows (PowerShell ou CMD):

```powershell
# Criar o ambiente virtual
python -m venv venv

# Ativar o ambiente virtual
.\venv\Scripts\Activate.ps1

# Se receber erro de permissão, execute:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### No Linux/macOS (Terminal):

```bash
# Criar o ambiente virtual
python3 -m venv venv

# Ativar o ambiente virtual
source venv/bin/activate
```

> **💡 Dica**: Após ativar, você verá `(venv)` no início do seu terminal, indicando que o ambiente está ativo.

### 3️⃣ Instale as Dependências

```bash
# Com o ambiente virtual ativado
pip install -r requirements.txt

# Ou para atualizar pip primeiro (opcional mas recomendado)
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4️⃣ Configure as Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto com suas credenciais:

```bash
# .env
CALLMEBOT_API_KEY=seu_api_key_aqui
TELL_ME_NUMBER=seu_numero_whatsapp_aqui
```

**Como obter as credenciais:**

- **CALLMEBOT_API_KEY**: Visite [callmebot.com](https://www.callmebot.com/blog/free-api-whatsapp-messages/) e siga as instruções
- **TELL_ME_NUMBER**: Seu número de WhatsApp no formato internacional (ex: `5511999999999`)

> ⚠️ **Segurança**: Nunca compartilhe seu arquivo `.env` ou comita-o no Git!

---

## 💻 Como Usar

### Executar o Script

```bash
# Com o ambiente virtual ativado
python main.py
```

O script irá:
1. Buscar a cotação de Bitcoin em Real (BRL)
2. Enviar a cotação via WhatsApp
3. Buscar a cotação de Bitcoin em Dólar (USD)
4. Enviar nova mensagem via WhatsApp

### Exemplo de Saída

```
URL enviada: https://api.callmebot.com/whatsapp.php?phone=5511999999999&text=Cotação do Biticoin (BRL): R$ 123.456,78&apikey=abc123...
Resposta: Messages sent successfully.

URL enviada: https://api.callmebot.com/whatsapp.php?phone=5511999999999&text=Cotação do Biticoin (USD): $ 24.567,89&apikey=abc123...
Resposta: Messages sent successfully.
```

---

## 📚 Documentação dos Módulos

### `CoinConversorService`

Responsável pela conversão de moedas em tempo real.

```python
from clients.conversor_service import CoinConversorService

conversor = CoinConversorService()
valor = conversor.converter('BTC', 'BRL')  # Retorna o preço de Bitcoin em Real
```

**Métodos:**
- `converter(coin_origin: str, coin_target: str) -> str`: Converte entre moedas

---

### `CallMeBot`

Responsável pelo envio de mensagens WhatsApp.

```python
from clients.callmebot_service import CallMeBot

bot = CallMeBot()
bot.send_message(message='Olá, isso é uma mensagem automática!')
```

**Métodos:**
- `send_message(message: str) -> str`: Envia mensagem para WhatsApp

---

## 🎯 Boas Práticas

### ✅ Implementadas

- ✔️ Uso de ambiente virtual para isolamento
- ✔️ Variáveis de ambiente para dados sensíveis
- ✔️ Separação de responsabilidades em módulos
- ✔️ Tratamento de erros básico

### 📝 Recomendações

| Prática | Descrição |
|---------|-----------|
| **Versionamento** | Mantenha o `requirements.txt` atualizado |
| **Logging** | Implemente logs para melhor rastreabilidade |
| **Testes** | Adicione testes unitários conforme cresce o projeto |
| **Scheduling** | Use `APScheduler` para executar em intervalos automáticos |
| **Documentação** | Mantenha docstrings atualizadas |
| **Tipos** | Use type hints para melhor legibilidade |

---

## 🔧 Troubleshooting

### ❌ Erro: "ModuleNotFoundError: No module named 'clients'"

**Solução**: Verifique se está executando do diretório raiz do projeto e que o arquivo `clients/__init__.py` existe.

### ❌ Erro: "401 Unauthorized" do CallMeBot

**Solução**: Verifique se suas credenciais no arquivo `.env` estão corretas.

### ❌ Erro: "404" ao converter moeda

**Solução**: Verifique se os códigos de moeda existem (ex: BTC, USD, BRL, EUR).

### ❌ Mensagem não chega no WhatsApp

**Solução**:
1. Confira o número no formato correto (+5511999999999)
2. Salve o número do CallMeBot no seu WhatsApp
3. Envie uma mensagem "oi" para iniciar a conversa

---

## 📦 Desativar o Ambiente Virtual

Quando terminar de trabalhar:

```bash
# Windows, Linux ou macOS
deactivate
```

---

## 🤝 Contribuindo

Sugestões de melhorias:

1. Adicionar mais pares de moedas
2. Implementar scheduling automático
3. Adicionar banco de dados para histórico
4. Criar interface web
5. Adicionar testes automatizados

---

## 📄 Licença

Este projeto é fornecido como é, para fins educacionais.

---

## 📞 Suporte

Para dúvidas ou problemas:

- Revise a seção **Troubleshooting**
- Consulte a documentação das APIs
- Verifique os logs de erro

---

## 🎓 Créditos

Desenvolvido como projeto educacional para práticas de integração de APIs em Python.

---

## 📅 Última Atualização

Janeiro de 2026

---

**Desenvolvido com ❤️ em Python**
