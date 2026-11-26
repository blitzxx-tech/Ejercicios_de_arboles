#Ejercicio 1

class Nodo:
    def __init__(self, valor, izquierdo=None, derecho=None):
        self.valor = valor
        self.izquierdo = izquierdo
        self.derecho = derecho


def preorden(nodo):
    if nodo is not None:
        print(nodo.valor, end=" ")
        preorden(nodo.izquierdo)
        preorden(nodo.derecho)


raiz = Nodo(
    50,
    Nodo(30, Nodo(20), Nodo(40)),
    Nodo(70, Nodo(60), Nodo(80))
)

print("Resultado: ", end=" ")
preorden(raiz)

#Ejercicio 2

def inorden(nodo):
    if nodo is not None:
        inorden(nodo.izquierdo)
        print(nodo.valor, end=" ")
        inorden(nodo.derecho)

#Ejercicio 3

def postorden(nodo):
    if nodo is not None:
        postorden(nodo.izquierdo)
        postorden(nodo.derecho)
        print(nodo.valor, end=" ")

#Ejercicio 4

from collections import deque

def por_niveles(raiz):
    if raiz is None:
        return

    cola = deque()
    cola.append(raiz)

    while cola:
        nodo = cola.popleft()
        print(nodo.valor, end=" ")

        if nodo.izquierdo is not None:
            cola.append(nodo.izquierdo)

        if nodo.derecho is not None:
            cola.append(nodo.derecho)