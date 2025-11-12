lista = [7,3,2,4,5,1,6]
#1. Bubble Sort -> Passar a bolha para cima. Se ninguém troca, tá ordenado.
def bubble_sort(lista):
    n = len(lista)  # pega o tamanho da lista
    for i in range(n-1):  # percorre a lista várias vezes
        houve_troca = False # flag para saber se houve troca
        for j in range(0, n-i-1): # percorre até o elemento que ainda não está no final ordenado
            if lista[j] > lista[j+1]:  # se estiver fora de ordem, troca
                lista[j], lista[j+1] = lista[j+1], lista[j]
                houve_troca = True # registrou que houve troca
        if not houve_troca:  # se não teve troca, já está ordenado → para mais cedo
            break
    return lista # retorna lista ordenada

#2. Quick Sort -> Escolhe pivô, separa em 3 listas, junta ordenado.
def quick_sort(lista):
    if len(lista) <= 1:  # caso base — lista com 0 ou 1 elemento já está ordenada
        return lista

    pivo = lista[len(lista) // 2]

    menores = [x for x in lista if x<pivo] # separa os elementos menores, iguais e maiores que o pivô
    iguais = [x for x in lista if x == pivo]
    maiores = [x for x in lista if x>pivo]


    return quick_sort(menores) + iguais + quick_sort(maiores)  # recursivamente ordena menores e maiores, e junta tudo

#3. Insertion Sort -> Pega um item e coloca na posição certa entre os anteriores.
def insertion_sort(lista):
    n = len(lista)  # pega o tamanho da lista
    for i in range(1,n): # começa do segundo elemento até o final
        chave = lista[i] # elemento atual a ser inserido na parte ordenada
        j = i-1  # índice do último elemento já ordenado
        while j >= 0 and chave < lista[j]:  # move os elementos maiores que a chave uma posição pra frente
            lista[j+1] = lista[j]
            j -= 1
        lista[j+1] = chave    # coloca a chave na posição correta
    return lista # retorna lista ordenada

#4. Shell Sort -> Insertion sort com pulo
def shell_sort(lista):
    n = len(lista) # tamanho da lista
    gap = n // 2 # inicia com um intervalo (gap) grande, metade da lista
    while gap > 0: # enquanto o gap for maior que zero, continua
        for i in range(gap, n): # percorre a lista a partir do gap até o final
            temp = lista[i] # elemento atual a ser reposicionado
            j = i
            while j >= gap and lista[j-gap] > temp:  # faz uma espécie de "insertion sort" com base no gap
                lista[j] = lista[j-gap]  # move valores maiores para frente
                j -= gap
            lista[j] = temp # coloca o valor na posição correta
        gap //= 2 # reduz o gap pela metade a cada iteração
    return lista  # retorna a lista ordenada

#5. Merge Sort -> Divide tudo até ficar mínimo, depois junta em ordem.
def merge_sort(lista):
    if len(lista) <= 1: # Caso base: lista de tamanho 0 ou 1 já está ordenada
        return lista

    meio = len(lista) // 2 # Divide a lista ao meio
    esquerda = merge_sort(lista[:meio])  # Pega primeira metade
    direita = merge_sort(lista[meio:]) # Pega segunda metade
    return merge(esquerda, direita)  # Junta as metades ordenadas

def merge(esquerda, direita):
    resultado = []
    j = i = 0  # índices para percorrer esquerda e direita
    while i < len(esquerda) and j < len(direita): # Compara elemento por elemento e monta lista ordenada
        if esquerda[i] < direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
    resultado.extend(esquerda[i:])  # Se ainda restar elemento em uma das metades, adiciona tudo
    resultado.extend(direita[j:])
    return resultado

#6. Selection Sort -> Procura o menor e coloca no começo.
def selection_sort(lista):
    for i in range(len(lista)-1):   # Percorre toda a lista
        menor_indice = i  # Assume que o atual é o menor
        for j in range(i+1, len(lista)):   # Procura um menor elemento no restante da lista
            if lista[j] < lista[menor_indice]:
                menor_indice = j
        if menor_indice != i: # Se encontrou menor, troca com a posição atual
            lista[i], lista[menor_indice] = lista[menor_indice], lista[i]
    return lista

#7. Heap Sort -> constrói uma árvore onde a raiz é o maior; pega a raiz e joga pro fim, depois reajusta.
def heap_sort(lista):
    n = len(lista)   # tamanho da lista
    for i in range(n//2-1,-1,-1): # 1) Constrói um max-heap a partir do array  # começa em n//2 - 1 (último nó que tem filho) e vai até a raiz 0
        heapify(lista, n, i)
    for i in range(n-1,0,-1):   # 2) Extrai elementos um a um do heap (coloca o maior no fim)
        lista[i], lista[0] = lista[0], lista[i] # move maior para a posição final
        heapify(lista, i, 0) # restaura heap no prefixo de tamanho i
    return lista

def heapify(lista, n, i):
    maior = i  # assume que a raiz (i) é a maior
    esquerda = 2*i+1  # índice do filho esquerdo
    direita = 2*i+2 # índice do filho direito
    if esquerda < n and lista[esquerda] > lista[maior]:   # se o filho esquerdo existir e for maior, atualiza
        maior = esquerda
    if direita < n and lista[direita] > lista[maior]:   # se o filho direito existir e for maior, atualiza
        maior = direita
    if maior != i: # se o maior não for a raiz, troca e continua descendo
        lista[i], lista[maior] = lista[maior], lista[i]
        heapify(lista, n, maior)

#8. Bucket Sort
def bucket_sort(lista):
    if len(lista) == 0:
        return lista
    n = len(lista)
    max_val = max(lista)  # maior valor para normalizar
    buckets = [[] for _ in range(n)] # cria n baldes

    for num in lista:  # distribui cada número no bucket apropriado
        indice = int(num*n) // (max_val + 1) # escala para 0..n-1: (num * n) // (max_val + 1)
        if indice == n: # proteção caso num == max_val e divisão arredonde
            indice = n - 1
        buckets[indice].append(num)

    for i in range(n):   # ordena cada bucket (aqui usamos sorted(), poderia ser insertion sort)
        buckets[i] = sorted(buckets[i])

    resultado = [] # concatena os buckets na ordem
    for bucket in buckets:
        resultado.extend(bucket)

    return resultado

#9. Tim Sort
RUN = 32

def insertion_sorta(lista, left, right):
    for i in range(left + 1, right + 1):
        chave = lista[i]
        j = i - 1
        while j >= left and lista[j] > chave:
            lista[j+1] = lista[j]
            j -= 1
        lista[j+1] = chave

def mergea(lista, l, m, r):
    esquerda = lista[l:m+1]
    direita = lista[m+1:r+1]

    i = j = 0
    k = l

    while i < len(esquerda) and j < len(direita):
        if esquerda[i] <= direita[j]:
            lista[k] = esquerda[i]
            i += 1
        else:
            lista[k] = direita[j]
            j += 1
        k += 1

    while i < len(esquerda):
        lista[k] = esquerda[i]
        i += 1
        k += 1

    while j < len(direita):
        lista[k] = direita[j]
        j += 1
        k += 1

def tim_sort(lista):
    n = len(lista)

    # 1) Ordena blocos pequenos com insertion sort
    for i in range(0, n, RUN):
        insertion_sorta(lista, i, min(i + RUN - 1, n - 1))

    # 2) Faz merge dos blocos, dobrando tamanho a cada passo
    tamanho = RUN
    while tamanho < n:
        for left in range(0, n, 2 * tamanho):
            mid = left + tamanho - 1
            right = min((left + 2 * tamanho - 1), (n - 1))
            if mid < right:
                mergea(lista, left, mid, right)
        tamanho *= 2

    return lista


#10.Counting Sort
def counting_sort(lista):
    max_val = max(lista) # Encontra o maior valor da lista (para saber até onde contar)

    contagem = [0]*(max_val+1)     # Cria uma lista de contagem, inicialmente com zeros

    for num in lista:
        contagem[num] += 1  # Conta quantas vezes cada número aparece

    resultado = []  # Reconstrói a lista ordenada usando as contagens
    for valor in range(len(contagem)): # percorre cada número possível
        for _ in range(contagem[valor]):  # adiciona 'valor' contagem[valor] vezes
            resultado.append(valor)

    return resultado

def main():
    try:
        print("Bubble Sort:", bubble_sort(lista))
        print("Quick Sort:", quick_sort(lista))
        print("Insertion Sort:", insertion_sort(lista))
        print("Shell Sort:", shell_sort(lista))
        print("Merge Sort:", merge_sort(lista))
        print("Selection Sort:", selection_sort(lista))
        print("Heap Sort:", heap_sort(lista))
        print("Bucket Sort:", bucket_sort(lista))
        print("Tim Sort:", tim_sort(lista))
        print("Counting Sort:", counting_sort(lista))
    except:
        print("erro")



if __name__ == '__main__':
    main()