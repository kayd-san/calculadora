# Calculadora

Calculadora desenvolvida em Python com operações matemáticas, tratamento de erros, testes automatizados e integração contínua.

## Funcionalidades

- Adição
- Subtração
- Multiplicação
- Divisão
- Tratamento de divisão por zero
- Raiz quadrada
- Tratamento de números negativos na raiz quadrada

## Tecnologias utilizadas

- Python 3.12
- Git e GitHub
- GitHub Actions
- Unittest
- Flake8

## Como executar os testes

```bash
python -m unittest discover -s tests -v
```

## Verificação de qualidade

```bash
python -m flake8 src tests --max-line-length=100
```

## Estrutura do projeto

- `src/`: código-fonte da calculadora
- `tests/`: testes automatizados
- `.github/workflows/`: configuração da pipeline CI/CD
- `.gitignore`: arquivos ignorados pelo Git

## Pipeline CI/CD

A pipeline utiliza GitHub Actions e possui quatro etapas:

- **Build:** verifica a sintaxe dos arquivos Python.
- **Test:** executa o Flake8 e os testes automatizados.
- **Package:** gera um arquivo ZIP com o projeto.
- **Deploy:** prepara o pacote para staging e produção.

O staging é executado automaticamente após alterações na branch `main`.

A preparação para produção é iniciada manualmente utilizando uma tag de versão.

**Observação:** os jobs de deploy preparam e armazenam o pacote, mas não publicam em um servidor externo.

## Versionamento

O projeto utiliza Conventional Commits e versionamento semântico.

## Autor

Kayk