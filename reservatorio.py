# nivel de água
# Importa a biblioteca colorama
import random

from colorama import Fore, Style, init

# Inicia o colorama
init(autoreset=True)

# Lista com os níveis do reservatório
niveis = [
    "Nível 1 - Muito baixo (crítico)",
    "Nível 2 - Baixo",
    "Nível 3 - Médio",
    "Nível 4 - Alto",
    "Nível 5 - Muito alto (alerta)"
]

# Função para definir a cor de cada nível
def definir_cor(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE

# Simulação do nível atual do reservatório
nivel_atual = int(input("Digite o nível do reservatório de (1 a 5) para ver seus estatus: "))

# Exibe a mensagem colorida
cor = definir_cor(nivel_atual)
print(cor + niveis[nivel_atual - 1])

# Restaura o estilo padrão
print(Style.RESET_ALL)