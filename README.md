# I2A2 Accounting Agent

Projeto do curso organizado como um pacote Python instalável.

## Requisitos

- Python 3.10 ou superior
- Git

## Configuração

Clone o repositório e entre na pasta do projeto. No PowerShell, crie e ative
um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
Copy-Item .env.example .env
```

Edite o `.env` recém-criado e defina sua própria chave do OpenRouter:

```dotenv
OPENROUTER_API_KEY=sua_chave_nova
```

O `.env` é ignorado pelo Git e não deve ser compartilhado. O `.env.example`
contém apenas o nome da variável; nunca coloque chaves reais no código ou em
arquivos versionados. Se uma chave já foi compartilhada publicamente, revogue-a
e crie outra.

## Classificar uma despesa

Com o ambiente virtual ativado e a chave configurada:

```powershell
python -m accounting_agent "papel e toner, R$ 480"
```

O comando envia a descrição ao modelo `openrouter/free` via OpenRouter e
imprime a classificação. Também é possível chamar a função em outro código:

```python
from accounting_agent.agents.classifier import classify_expense

resultado = classify_expense("papel e toner, R$ 480")
print(resultado)
```

Cada pessoa que clonar o repositório deve criar seu próprio `.venv`, instalar
as dependências e configurar sua própria chave localmente. Não compartilhe o
`.venv` nem o arquivo `.env`.

## Testes

```powershell
python -m pytest
```

## Estrutura

- `src/accounting_agent/`: código da aplicação
- `tests/`: testes automatizados
- `docs/`: documentação do projeto
