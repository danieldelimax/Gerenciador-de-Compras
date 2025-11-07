class GerenciadorDeCompras:
    
    # Contrutor aqui
    def __init__(self):
        self._lista_de_compras = []

    # Métodos para gerenciamento
    def adicionar(self, adc: str):
        self._lista_de_compras.append(adc)
    
    def remover(self, rmv: int):
        self._lista_de_compras.pop(rmv)

    def listar(self):
        if self._lista_de_compras == []:
            print("Lista Vazia.")
        else:
            for indice, item in enumerate(self._lista_de_compras):
                print(f"{indice} - {item}")

    def menu(self):
        while True:
            print("-----LISTA DE COMPRAS-----")
            print("[1] - Adicionar")
            print("[2] - Remover")
            print("[3] - Listar")
            print("[0] - Encerrar")
            print("--------------------------")
            print()
            
            #Escolher opção
            try:
                opc = int(input("Digite uma opção: "))
            except ValueError:
                print("Valor invalido. Tente novamente.")
                continue

            # Seleção e opção
            if opc == 1:
                adc = input("O que deseja adicionar: ")
                self.adicionar(adc)
            elif opc == 2:
                try:
                    rmv = input("Digite o indice para remover: ")
                    rmv = int(rmv)
                    self.remover(rmv)
                except ValueError:
                    print("Você deve digitar um numero!")
            elif opc == 3:
                self.listar()
            elif opc == 0:
                break
            else:
                print(f"Opção '{opc}' inválida!")

if __name__ == '__main__':
    lista_1 = GerenciadorDeCompras()
    lista_1.menu()