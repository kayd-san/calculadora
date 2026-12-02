

\# Calculadora



Calculadora desenvolvida em Python com as quatro operações matemáticas básicas, testes automatizados e integração contínua.



\## Funcionalidades



\- Adição

\- Subtração

\- Multiplicação

\- Divisão

\- Tratamento de divisão por zero



\## Tecnologias utilizadas



\- Python

\- Git e GitHub

\- GitHub Actions

\- Unittest

\- Flake8



\## Como executar



Execute os testes automatizados com:



```bash

python -m unittest discover -s tests -v

```



\## Verificação de qualidade



Execute:



```bash

python -m flake8 src tests --max-line-length=100

```



\## Estrutura do projeto



\- `src/`: código-fonte da calculadora

\- `tests/`: testes automatizados

\- `.github/workflows/`: configuração da pipeline CI/CD

\- `.gitignore`: arquivos ignorados pelo Git



\## Pipeline CI/CD



A pipeline será responsável por executar:



\- Build: preparação do projeto.

\- Test: execução dos testes e análise de qualidade.

\- Package: geração do pacote.

\- Deploy: entrega em staging e produção.



\## Versionamento



O projeto utiliza Conventional Commits e versionamento semântico.



\## Autor



Kayk



