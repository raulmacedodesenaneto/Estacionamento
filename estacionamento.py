class Estacionamento:
    def __init__(self, andares=3):
        self.andares = {f"Andar {i+1}": [] for i in range(andares)}

    def adicionar_carro(self, placa, andar=1):
        andar_chave = f"Andar {andar}"
        if andar_chave not in self.andares:
            raise ValueError(f"Andar inválido: {andar}. Use 1 a {len(self.andares)}.")
        self.andares[andar_chave].append(placa)

    def listar_carros(self):
        resultado = []
        for andar, carros in self.andares.items():
            resultado.append(f"{andar}: {len(carros)} carro(s)")
            for placa in carros:
                resultado.append(f"  - {placa}")
        return "\n".join(resultado)

    def total_carros(self):
        return sum(len(carros) for carros in self.andares.values())


def main():
    estacionamento = Estacionamento(andares=3)
    print("Bem-vindo ao estacionamento com 3 andares!")

    while True:
        print("\nOpções:")
        print("1 - Adicionar carro")
        print("2 - Ver lista de carros")
        print("3 - Ver total de carros")
        print("0 - Sair")

        escolha = input("Escolha uma opção: ").strip()
        if escolha == "1":
            placa = input("Digite a placa do carro: ").strip().upper()
            andar = input("Digite o andar (1-3): ").strip()
            if not andar.isdigit() or int(andar) not in [1, 2, 3]:
                print("Andar inválido. Tente novamente.")
                continue
            estacionamento.adicionar_carro(placa, int(andar))
            print(f"Carro {placa} adicionado no andar {andar}.")
        elif escolha == "2":
            print("\nCarros estacionados:")
            print(estacionamento.listar_carros())
        elif escolha == "3":
            print(f"Total de carros: {estacionamento.total_carros()}")
        elif escolha == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
