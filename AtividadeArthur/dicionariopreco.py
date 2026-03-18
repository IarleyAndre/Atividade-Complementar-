produtos = {
    "arroz": 20.50,
    "feijao": 8.90,
    "leite": 5.50,
    "pao": 1.00
}

buscar = input("Digite o nome do produto: ")

if buscar in produtos:
    print("Preco do produto:", produtos[buscar])
else:
    print("Produto nao encontrado")