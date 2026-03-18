def analisar_lista(lista):
    maior = max(lista)
    menor = min(lista)
    soma = sum(lista)
    return maior, menor, soma

numeros = []

for i in range(5):
    n = float(input("Digite um numero: "))
    numeros.append(n)

maior, menor, soma = analisar_lista(numeros)

print("Maior numero:", maior)
print("Menor numero:", menor)
print("Soma total:", soma)