# Banking-software

Pequeno sistema bancário em Python executado no terminal. O programa permite criar uma conta, consultar saldo, fazer depósitos e fazer saques por meio de um menu interativo.

## Funcionalidades

- Criar a primeira conta automaticamente ao escolher a opção de saldo
- Consultar saldo de uma conta existente
- Depositar valores em uma conta
- Sacar valores de uma conta
- Sair do programa

## Como funciona

O script mantém as contas em um dicionário chamado `accounts`, onde:

- a chave é o nome da conta
- o valor é o saldo disponível

Exemplo:

```python
accounts = {
    "JOAO SILVA": 150.0
}
```

## Menu

Ao executar o programa, o usuário vê estas opções:

1. Show Balance
2. Deposit
3. WithDraw
4. Quit

## Requisitos

- Python 3.10 ou superior
- Terminal compatível com o comando `clear`  
  - Em Linux e macOS funciona normalmente
  - No Windows, torna-se necessário trocar por `cls`

## Como executar

1. Salve o código em um arquivo `.py`
2. Abra o terminal na pasta do projeto
3. Execute:

```bash
python nome_do_arquivo.py
```

Se o seu sistema usar `python3`, use:

```bash
python3 nome_do_arquivo.py
```

## Estrutura das funções

### `menu()`

Exibe o menu principal e controla a navegação entre as opções.

### `show_balance()`

Mostra o saldo de uma conta existente.  
Se ainda não existir nenhuma conta, o programa pede para registrar a primeira.

### `deposit(accounts=accounts)`

Solicita uma conta e um valor para depósito, depois soma esse valor ao saldo.

### `withdraw(accounts=accounts)`

Solicita uma conta e um valor para saque, depois subtrai esse valor do saldo.

### `main()`

Função de entrada do programa, responsável por iniciar o menu.

## Validação de dados

O programa tenta evitar entradas inválidas com:

- `try/except` para valores numéricos
- validação do nome da conta
- verificação de opção entre `1` e `4`

## Observações

- O programa não salva os dados em arquivo, então as contas são perdidas ao fechar a execução.
- Para que o script rode corretamente como programa principal, o bloco final deve ser:

```python
if __name__ == "__main__":
    main()
```

## Próximos passos possíveis

- Salvar contas em arquivo JSON
- Criar transferência entre contas
- Permitir remover conta
- Corrigir o fluxo de saque e depósito para tratar melhor contas inexistentes

