preço = float(input("Digite o preço do produto : R$"))
desconto = float(input ("Digite o percentual de desconto (%):"))

valordesconto = preço * (desconto / 100)
novopreço = preço - valordesconto 

print("Valor do desconto : R$", valordesconto)
print("Novo preço do produto: R$", novopreço)


