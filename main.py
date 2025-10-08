
produtos = ["Airdots", "Com Fio", "M10", "Power"]
precos = [21.89, 10.19, 23.89, 34.99]
print("🛒 Bem-vindo à Loja do Luan!")
print("Produtos disponíveis:")

for i in range(len(produtos)):
    print(f"{i + 1} - {produtos[i]} (R${precos[i]:.2f})")
    
carrinho = []
total = 0

while True:
    escolha = input("\nDigite o número do produto que deseja (ou 'sair' para finalizar): ")

    if escolha.lower() == "sair":
        break

    # Converte escolha para número e valida
    indice = int(escolha) - 1

    if indice >= 0 and indice < len(produtos):
        produto_escolhido = produtos[indice]
        preco = precos[indice]

        carrinho.append(produto_escolhido)
        total += preco

        print(f"✅ {produto_escolhido} adicionado ao carrinho! Total parcial: R${total:.2f}")
    else:
        print("❌ Código inválido! Tente novamente.")
print("\n🧾 RESUMO DA COMPRA 🧾")
for item in carrinho:
    print("-", item)

print(f"Total a pagar: R${total:.2f}")
print("Obrigado pela preferência! 😄")

