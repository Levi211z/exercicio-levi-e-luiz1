"""
Exercício Prático 28 — Desenvolvimento de um CRUD em Arquivo Texto
Sistema de Cadastro de Alunos (Nome; Nota) usando arquivo .txt
"""

import os
from colorama import Fore, Style, init

init()

ARQUIVO = "alunos.txt"


# ---------------------------------------------------------
# FUNÇÕES AUXILIARES
# ---------------------------------------------------------

def exibir_titulo(texto):
    print(Fore.CYAN + "=" * 45)
    print(Fore.CYAN + texto.center(45))
    print(Fore.CYAN + "=" * 45 + Style.RESET_ALL)


def exibir_menu():
    exibir_titulo("SISTEMA DE ALUNOS")
    print(Fore.GREEN + "1 - Cadastrar aluno")
    print(Fore.BLUE + "2 - Listar alunos")
    print(Fore.YELLOW + "3 - Alterar aluno")
    print(Fore.RED + "4 - Excluir aluno")
    print(Fore.WHITE + "0 - Sair" + Style.RESET_ALL)


def ler_alunos():
    """Lê todos os alunos do arquivo e retorna uma lista de listas [nome, nota]."""
    alunos = []
    if not os.path.exists(ARQUIVO):
        return alunos

    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        linhas = arquivo.readlines()

    for linha in linhas:
        linha = linha.strip()
        if linha:
            dados = linha.split(";")
            if len(dados) == 2:
                alunos.append([dados[0], dados[1]])

    return alunos


def salvar_alunos(alunos):
    """Reescreve o arquivo inteiro com a lista de alunos fornecida."""
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        for aluno in alunos:
            arquivo.write(f"{aluno[0]};{aluno[1]}\n")


# ---------------------------------------------------------
# 1. CADASTRAR ALUNO
# ---------------------------------------------------------

def cadastrar_aluno():
    exibir_titulo("CADASTRAR ALUNO")

    nome = input("Digite o nome do aluno: ").strip()

    while True:
        try:
            # .replace(",", ".") permite digitar a nota com vírgula (ex: 7,5)
            nota = float(input("Digite a nota do aluno: ").strip().replace(",", "."))
            break
        except ValueError:
            print(Fore.RED + "Digite apenas números." + Style.RESET_ALL)
            # o "while True" volta e pede a nota novamente

    with open(ARQUIVO, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{nome};{nota}\n")

    print(Fore.GREEN + "Aluno cadastrado com sucesso!" + Style.RESET_ALL)


# ---------------------------------------------------------
# 2. LISTAR ALUNOS
# ---------------------------------------------------------

def listar_alunos():
    exibir_titulo("ALUNOS CADASTRADOS")

    if not os.path.exists(ARQUIVO):
        print(Fore.RED + "Aluno não encontrado." + Style.RESET_ALL)
        return

    alunos = ler_alunos()

    if not alunos:
        print(Fore.RED + "Aluno não encontrado." + Style.RESET_ALL)
        return

    print(f"{'NOME':<20}{'NOTA':<10}{'STATUS':<10}")
    print("-" * 40)

    for nome, nota in alunos:
        nota_float = float(nota)
        if nota_float >= 6:
            status = Fore.GREEN + "APROVADO" + Style.RESET_ALL
        else:
            status = Fore.RED + "REPROVADO" + Style.RESET_ALL
        print(f"{nome:<20}{nota_float:<10}{status}")


# ---------------------------------------------------------
# 3. ALTERAR ALUNO
# ---------------------------------------------------------

def alterar_aluno():
    exibir_titulo("ALTERAR ALUNO")

    if not os.path.exists(ARQUIVO):
        print(Fore.RED + "Aluno não encontrado." + Style.RESET_ALL)
        return

    alunos = ler_alunos()

    if not alunos:
        print(Fore.RED + "Aluno não encontrado." + Style.RESET_ALL)
        return

    # "while True" externo: se o nome não for encontrado, pede o nome novamente
    while True:
        nome_busca = input("Digite o nome do aluno que deseja alterar: ").strip()

        encontrado = False
        for aluno in alunos:
            if aluno[0].lower() == nome_busca.lower():
                encontrado = True
                novo_nome = input("Digite o novo nome: ").strip()

                while True:
                    try:
                        # .replace(",", ".") permite digitar a nota com vírgula
                        nova_nota = float(input("Digite a nova nota: ").strip().replace(",", "."))
                        break
                    except ValueError:
                        print(Fore.RED + "Digite apenas números." + Style.RESET_ALL)

                aluno[0] = novo_nome
                aluno[1] = str(nova_nota)
                break

        if encontrado:
            salvar_alunos(alunos)
            print(Fore.GREEN + "Aluno alterado com sucesso!" + Style.RESET_ALL)
            break
        else:
            print(Fore.RED + "Aluno não encontrado." + Style.RESET_ALL)
            # o "while True" externo volta e pede o nome novamente


# ---------------------------------------------------------
# 4. EXCLUIR ALUNO
# ---------------------------------------------------------

def excluir_aluno():
    exibir_titulo("EXCLUIR ALUNO")

    if not os.path.exists(ARQUIVO):
        print(Fore.RED + "Aluno não encontrado." + Style.RESET_ALL)
        return

    alunos = ler_alunos()

    if not alunos:
        print(Fore.RED + "Aluno não encontrado." + Style.RESET_ALL)
        return

    nome_busca = input("Digite o nome do aluno que deseja excluir: ").strip()

    novos_alunos = [a for a in alunos if a[0].lower() != nome_busca.lower()]

    if len(novos_alunos) == len(alunos):
        print(Fore.RED + "Aluno não encontrado." + Style.RESET_ALL)
    else:
        salvar_alunos(novos_alunos)
        print(Fore.GREEN + "Aluno excluído com sucesso!" + Style.RESET_ALL)


# ---------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------

def main():
    while True:
        exibir_menu()
        opcao = input(Fore.MAGENTA + "Escolha uma opção: " + Style.RESET_ALL).strip()

        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            listar_alunos()
        elif opcao == "3":
            alterar_aluno()
        elif opcao == "4":
            excluir_aluno()
        elif opcao == "0":
            print(Fore.CYAN + "Encerrando o sistema..." + Style.RESET_ALL)
            break
        else:
            print(Fore.YELLOW + "Opção inválida! Tente novamente." + Style.RESET_ALL)

        print()


if __name__ == "__main__":
    main()
