nomes = []

for i in range(5):
    nome = input(f"Digite o {i+1}° nome: ")
    nomes.append(nome)

try:
    indice = int(input("Digite um índice para acessar um nome da lista: "))
    print("Nome encontrado: ", nomes[indice])

except IndexError:
    print("Erro: o índice informado não existe na lista.")

except ValueError: 
    print("Erro: você deve digitar um número inteiro para o índice.")