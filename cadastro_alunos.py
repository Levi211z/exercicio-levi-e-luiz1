"""
Exercício Prático 28 — Desenvolvimento de um CRUD em Arquivo Texto
Sistema de Cadastro de Alunos (Nome; Nota) usando arquivo .txt

Versão corrigida:
- Nome não aceita números
- Nota não aceita letras (e valida faixa 0 a 10)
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
# FUNÇÕES DE VALIDAÇÃO (NOVAS)
# ---------------------------------------------------------

def ler_nome_valido(mensagem="Digite o nome do aluno: "):
    """
    Pede o nome até que seja válido:
    - não pode ser vazio
    - não pode conter números
    - deve conter apenas letras, espaços, acentos, apóstrofo e hífen
    """
    while True:
        nome = input(mensagem).strip()

        if not nome:
            print(Fore.RED + "O nome não pode ficar vazio." + Style.RESET_ALL)
            continue

        if any(caractere.isdigit() for caractere in nome):
            print(Fore.RED + "O nome não pode conter números." + Style.RESET_ALL)
            continue

        # Permite letras (com acentos), espaços, hífen e apóstrofo
        nome_valido = all(
            caractere.isalpha() or caractere in " -'"
            for caractere in nome
        )

        if not nome_valido:
            print(Fore.RED + "O nome deve conter apenas letras." + Style.RESET_ALL)
            continue

        return nome


def ler_nota_valida(mensagem="Digite a nota do aluno: "):
    """
    Pede a nota até que seja válida:
    - deve ser um número (aceita vírgula ou ponto)
    - deve estar entre 0 e 10
    """
    while True:
        entrada = input(mensagem).strip().replace(",", ".")

        try:
            nota = float(entrada)
        except ValueError:
            print(Fore.RED + "Digite apenas números para a nota." + Style.RESET_ALL)
            continue

        if nota < 0 or nota > 10:
            print(Fore.RED + "A nota deve estar entre 0 e 10." + Style.RESET_ALL)
            continue

        return nota


# ---------------------------------------------------------
# 1. CADASTRAR ALUNO
# ---------------------------------------------------------

def cadastrar_aluno():
    exibir_titulo("CADASTRAR ALUNO")

    nome = ler_nome_valido()
    nota = ler_nota_valida()

    try:
        with open(ARQUIVO, "a", encoding="utf-8") as arquivo:
            arquivo.write(f"{nome};{nota}\n")
    except OSError as erro:
        print(Fore.RED + f"Erro ao salvar o arquivo: {erro}" + Style.RESET_ALL)
        return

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
        try:
            nota_float = float(nota)
        except ValueError:
            # Protege a listagem caso o arquivo tenha sido editado manualmente
            # e contenha uma nota inválida.
            print(f"{nome:<20}{'INVÁLIDA':<10}")
            continue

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

    nome_busca = input("Digite o nome do aluno que deseja alterar: ").strip()

    encontrado = False
    for aluno in alunos:
        if aluno[0].lower() == nome_busca.lower():
            encontrado = True
            aluno[0] = ler_nome_valido("Digite o novo nome: ")
            aluno[1] = str(ler_nota_valida("Digite a nova nota: "))
            break

    if encontrado:
        try:
            salvar_alunos(alunos)
        except OSError as erro:
            print(Fore.RED + f"Erro ao salvar o arquivo: {erro}" + Style.RESET_ALL)
            return
        print(Fore.GREEN + "Aluno alterado com sucesso!" + Style.RESET_ALL)
    else:
        print(Fore.RED + "Aluno não encontrado." + Style.RESET_ALL)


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
        try:
            salvar_alunos(novos_alunos)
        except OSError as erro:
            print(Fore.RED + f"Erro ao salvar o arquivo: {erro}" + Style.RESET_ALL)
            return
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
