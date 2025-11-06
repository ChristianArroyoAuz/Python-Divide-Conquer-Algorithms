from IPython.display import clear_output
from heapq import heappop, heappush
import matplotlib.pyplot as plt
from colorama import Fore
import networkx as nx
import random
import time
import math
import sys

def base():
    print("                                                   ")
    print(Fore.BLUE + '\t\t\t ALGRITMOS QUICKSORT y MERGESORT \t\t\t')
    print(Fore.BLACK + 'Opciones de Ingreso:')
    print('\t 1. Ingrese "1" para Algoritmo de QuickSort.')
    print('\t 2. Ingrese "2" para Algoritmo de MergeSort.')
    print('\t 3. Ingrese "3" para Algoritmo de Suma Recursiva DyV.')
    print('\t 4. Ingrese "4" para Algoritmo de Número de Elementos en una Lista.')
    print('\t 5. Ingrese "5" para Algoritmo de Mayor Elemento en una Lista.')
    print('\t 6. Ingrese "6" para Algoritmo de Búsqueda Binaria.')
    print('\t 7. Ingrese "0" para Salir.')
    opcion_lazy = input("\t  " + "¿Cual es tu opción?: ")
    if opcion_lazy.isdigit() & len(opcion_lazy) != 0:
        clear_output(wait=True)
        tipo_seleccion(int(opcion_lazy))
    else:
        clear_output(wait=True)
        print("                                                                                              ")
        print(Fore.RED + "\t  Opción Erronea - Solo se permiten números enteros positivos.  \t\n" + Fore.BLACK)
        base()

def quicksort():
    print("                                                                ")
    print(Fore.BLUE + '\t\t\t ALGORITMO QUICKSORT \t\t\t' + Fore.BLACK)
    print("                                                                ")
    print(Fore.BLACK + 'Información del Proceso:')
    def partition(array, low, high):
        pivot = array[high]
        print("\t\t" + "Pivote: " + str(pivot))
        print("\t\t" + "Arreglo Recibido: " + str(array))
        i = low - 1
        for j in range(low, high):
            if array[j] <= pivot:
                i = i + 1
                (array[i], array[j]) = (array[j], array[i])
                print("\t\t" + "Elementos Menores al Pivote: " + str(array[i]))
            else:
                print("\t\t" + "Elementos Mayores al Pivote: " + str(array[j]))
        (array[i + 1], array[high]) = (array[high], array[i + 1])
        return i + 1
    def quickSort(array, low, high):
        if low < high:
            pi = partition(array, low, high)
            print("\t\t" + "Arreglo Parcialmente Ordenado: " + str(array))
            print("               ")
            quickSort(array, low, pi - 1)
            quickSort(array, pi + 1, high)
    data = [8, 1, 7, 4, 15, 10, 9, -2]
    print("\t                    ")
    print(Fore.RED + "\tLista Desordenada: " + Fore.BLACK)
    print(Fore.RED + "\t" + str(data) + Fore.BLACK)
    size = len(data)
    print("\t                                                                    ")
    print("\tSecuencia de ordenamiento con QuickSort: ")
    quickSort(data, 0, size - 1)
    print("\t                                                                             ")
    print(Fore.GREEN + "\tLista Ordenada con QuickSort en orden ascendente: " + Fore.BLACK)
    print(Fore.GREEN + "\t" + str(data) + Fore.BLACK)
    salir()

def mergesort():
    print("                                                                ")
    print(Fore.BLUE + '\t\t\t ALGORITMO MERGESORT \t\t\t' + Fore.BLACK)
    print("                                                                ")
    print(Fore.BLACK + 'Información del Proceso:')
    def mergeSort(arr):
        if len(arr) > 1:
            print("\t\tDivisión del arreglo: " + str(arr))
            mid = len(arr)//2
            L = arr[:mid]
            R = arr[mid:]
            print("\t\t\t" + "Lado Izquierdo: " + str(L) + "\t\t" + "Lado Derecho: " + str(R))
            print("                                                                         ")
            mergeSort(L)
            mergeSort(R)
            i = j = k = 0
            while i < len(L) and j < len(R):
                if L[i] <= R[j]:
                    arr[k] = L[i]
                    i += 1
                else:
                    arr[k] = R[j]
                    j += 1
                k += 1
            while i < len(L):
                arr[k] = L[i]
                i += 1
                k += 1
            while j < len(R):
                arr[k] = R[j]
                j += 1
                k += 1
    if __name__ == '__main__':
        arr = [8, 15, 12, 11, 13, 5, 6, 7, 1]
        print(Fore.RED + "\tLista Desordenada: " + Fore.BLACK)
        print(Fore.RED + "\t" + str(arr) + Fore.BLACK)
        print("                                           ")
        print("\tSecuencia de ordenamiento con MergeSort: ")
        mergeSort(arr)
        print("                                                                              ")
        print(Fore.GREEN + "\tLista Ordenada con MergeSort en orden ascendente: " + Fore.BLACK)
        print(Fore.GREEN + "\t" + str(arr) + Fore.BLACK)
    salir()

def ejercicio_1():
    print("                                                                ")
    print(Fore.BLUE + '\t\t\t SUMA RECURSIVA DyV \t\t\t' + Fore.BLACK)
    print("                                                                ")
    print(Fore.BLACK + 'Información del Proceso:')
    def suma(lista):
        if len(lista) == 1:
            print("                                                          ")
            print(Fore.MAGENTA + "\tEl caso base es: " + str(lista) + Fore.BLACK)
            print("                                                          ")
            print("\tSecuencia de Suma: ")
            return lista[0]
        else:
            nuevaL = lista[1:]
            print("\t\tLlamada recursiva: " + str(lista[0]) + " + " + "suma(" + str(nuevaL) + ")")
            retorno = lista[0] + suma(nuevaL)
            print("\t\tSumando los elementos: " + str(retorno) + " --> " + str(lista))
            return retorno
    print("                                                                           ")
    print(Fore.RED + "\t" + "Elementos de la lista: " + "[2, 10, 3, 20, 1]" + Fore.BLACK)
    print("                                   ")
    print("\tSecuencia de Apilamiento: ")
    print(Fore.GREEN + "\n\tEl Resultado de la Suma es: " + str(suma([2, 10, 3, 20, 1])) + Fore.BLACK)
    salir()

def ejercicio_2():
    print("                                                                ")
    print(Fore.BLUE + '\t\t\t NÚMERO DE ELEMENTOS EN UNA LISTA \t\t\t' + Fore.BLACK)
    print("                                                                ")
    print(Fore.BLACK + 'Información del Proceso:')
    def contador(lista):
        if len(lista) == 0:
            print("                                                          ")
            print(Fore.MAGENTA + "\tEl caso base es: " + str(lista) + Fore.BLACK)
            print("                                                          ")
            print("\tSecuencia de Conteo: ")
            return 0
        else:
            nuevaL = lista[1:]
            print("\t\tLlamada recursiva: " + str(lista[0]) + " + " + "contador(" + str(nuevaL) + ")")
            retorno = 1 + contador(nuevaL)
            print("\t\tContando los elementos: " + str(retorno) + " --> " + str(lista))
            return retorno
    print("                                                                           ")
    print(Fore.RED + "\t" + "Elementos de la lista: " + "[4, 40, 2, 20, 1, 10, 3, 30]" + Fore.BLACK)
    print("                                   ")
    print("\tSecuencia de Apilamiento: ")
    print(Fore.GREEN + "\n\tNúmero de Elementos en la lista es: " + str(contador([4, 40, 2, 20, 1, 10, 3, 30])) + Fore.BLACK)
    salir()

def ejercicio_3():
    print("                                                                ")
    print(Fore.BLUE + '\t\t\t MAYOR ELEMENTO EN UNA LISTA \t\t\t' + Fore.BLACK)
    print("                                                                ")
    print(Fore.BLACK + 'Información del Proceso:')
    def mayor(lista):
        if len(lista) == 1:
            print("                                                          ")
            print(Fore.MAGENTA + "\tEl caso base es: " + str(lista) + Fore.BLACK)
            print("                                                          ")
            print("\tSecuencia de Conteo: ")
            return lista[0]
        else:
            nuevaL = lista[1:]
            print("\t\tLlamada recursiva: " + str(lista[0]) + " + " + "mayor(" + str(nuevaL) + ")")
            retorno = mayor(nuevaL)
            print("\t\tVerificando los elementos: " + str(retorno) + " --> " + str(lista[1:]))
            return retorno if retorno > lista[0] else lista [0]
    print("                                                                           ")
    print(Fore.RED + "\t" + "Elementos de la lista: " + "[2, 29, 13, 19, 11, 5, 17, 7, 23, 3]" + Fore.BLACK)
    print("                                   ")
    print("\tSecuencia de Apilamiento: ")
    print(Fore.GREEN + "\n\tNúmero de Elementos en la lista es: " + str(mayor([2, 29, 23, 19, 11, 5, 17, 7, 13, 3])) + Fore.BLACK)
    salir()
    
def ejercicio_4():
    print("                                                                ")
    print(Fore.BLUE + '\t\t\t BÚSQUEDA BINAMRIA \t\t\t' + Fore.BLACK)
    print("                                                                ")
    print(Fore.BLACK + 'Información del Proceso:')
    conjunto_inicial = set()
    while len(conjunto_inicial) < 10:
        conjunto_inicial.add(random.randint(0, 100))
    lista_ordenada = sorted(list(conjunto_inicial))
    print("                                                                     ")
    print(Fore.RED + "\tElementos de la lista: " + str(lista_ordenada) + Fore.BLACK)
    print("                                                      ")
    elemento_buscar = int(input("\t" + "¿Que estas buscando?: "))
    inicio_0 = time.time()
    def busqueda_binaria(valor):
        inicio = 0
        final = len(lista_ordenada) - 1
        print("                            ")
        print("\tSecuencia de División: ")
        while inicio <= final:
            mitad = (inicio + final) // 2
            time.sleep(0.01)
            if valor == lista_ordenada[mitad]:
                time.sleep(0.01)
                print("\t\tLlamada recursiva: " + str(lista_ordenada[mitad]) + " --> " + "[" + str(lista_ordenada[mitad]) + "]")
                return mitad
            elif valor > lista_ordenada[mitad]:
                print("\t\tLlamada recursiva: " + str(lista_ordenada[mitad]) + " --> " + str(lista_ordenada[mitad + 1:]))
                time.sleep(0.01)
                inicio = mitad + 1
            else:
                print("\t\tLlamada recursiva: " + str(lista_ordenada[mitad]) + " --> " + str(lista_ordenada[0:mitad]))
                time.sleep(0.01)
                final = mitad - 1
        return None
    def buscar_valor(valor):
        respuesta_busqueda = busqueda_binaria(valor)
        if respuesta_busqueda is None:
            fin_0 = time.time()
            print("                                                                                       ")
            print(Fore.RED + "\t" + "Log(n): " + str(round(math.log2(len(lista_ordenada)), 2)) + Fore.BLACK)
            print(Fore.RED + "\t" + f"Tiempo de busqueda binario: {fin_0 - inicio_0} segundos." + Fore.BLACK)
            return Fore.RED + "\t" + "Elemento " + str(elemento_buscar) + " no encontrado. El elemento no pertenece a la lista."
        else:
            fin_0 = time.time()
            print("                                                                                         ")
            print(Fore.GREEN + "\t" + "Log(n): " + str(round(math.log2(len(lista_ordenada)), 2)) + Fore.BLACK)
            print(Fore.GREEN + "\t" + f"Tiempo de busqueda binario: {fin_0 - inicio_0} segundos." + Fore.BLACK)
            return Fore.GREEN + "\t" + "Elemento " + str(elemento_buscar) + " encontrado en la posición: " + str(lista_ordenada.index(elemento_buscar))
    print(buscar_valor(elemento_buscar))
    salir()
    
def default_1():
    clear_output(wait = True)
    print(Fore.RED + "                                                                    ")
    print(Fore.RED + "\t  Opción Erronea - Ingrese una de las opciones establecidas.  \t\n")
    base()

def tipo_seleccion(numero_0):
    return opciones_quick_merge.get(numero_0, default_1)()

def salir():
    print("                                                     ")
    print(Fore.BLUE + '\t\t\t ADIÓS HASTA LA PRÓXIMA \t\t\t' + Fore.BLACK)
    sys.exit()

opciones_quick_merge = {
    1: quicksort,
    2: mergesort,
    3: ejercicio_1,
    4: ejercicio_2,
    5: ejercicio_3,
    6: ejercicio_4,
    0: salir
    }

base()