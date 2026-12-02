
def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ValueError("Não é possível dividir por zero")
    return a / b


def raiz_quadrada(numero):
    if numero < 0:
        raise ValueError("Não existe raiz quadrada real de número negativo")
    return numero ** 0.5
