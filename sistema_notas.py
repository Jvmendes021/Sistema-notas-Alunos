# ===============================================
# Arquivo: sistema_notas.py
# ===============================================

# Função para cadastrar notas de um aluno
def cadastrar_notas():
    """
    Solicita que o usuário digite as notas do aluno.
    Permite digitar 'sair' para encerrar o cadastro.
    Retorna uma lista de notas válidas (entre 0 e 10).
    """
    notas = []
    print("\nDigite as notas do aluno (0 a 10). Digite 'sair' para encerrar.")

    while True:
        entrada = input("Nota: ")
        if entrada.lower() == "sair":
            break
        try:
            nota = float(entrada)
            if 0 <= nota <= 10:
                notas.append(nota)  # Adiciona nota válida à lista
            else:
                print("⚠️ A nota deve estar entre 0 e 10.")
        except ValueError:
            print("⚠️ Digite um número válido ou 'sair'.")
    
    return notas

# Função para calcular a média das notas
def calcular_media(notas):
    """
    Calcula a média das notas fornecidas.
    Retorna 0 se a lista estiver vazia.
    """
    if notas:
        return round(sum(notas) / len(notas), 2)
    return 0

# Função para determinar a situação do aluno
def verificar_situacao(media):
    """
    Retorna a situação do aluno com base na média:
    - Média >= 7: Aprovado
    - Média >= 5: Recuperação
    - Média < 5: Reprovado
    """
    if media >= 7:
        return "Aprovado ✅"
    elif media >= 5:
        return "Recuperação ⚠️"
    else:
        return "Reprovado ❌"

# Função para exibir relatório de um aluno
def exibir_relatorio(nome, notas, media, situacao):
    """
    Exibe um relatório completo do aluno:
    nome, notas, média e situação.
    """
    print("\n===== RELATÓRIO DO ALUNO =====")
    print(f"Aluno: {nome}")
    print(f"Notas: {notas if notas else 'Nenhuma'}")
    print(f"Média: {media}")
    print(f"Situação: {situacao}")
    print("==============================\n")

# Função principal que gerencia o sistema
def main():
    alunos = {}  # Dicionário para armazenar os dados dos alunos

    while True:
        # Menu principal
        print("\n=== MENU ===")
        print("1 - Cadastrar aluno e notas")
        print("2 - Relatório de um aluno")
        print("3 - Relatório de todos os alunos")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            # Cadastro de um novo aluno
            nome = input("\nNome do aluno: ")
            notas = cadastrar_notas()
            media = calcular_media(notas)
            situacao = verificar_situacao(media)
            alunos[nome] = {"notas": notas, "media": media, "situacao": situacao}
            print(f"\n✅ Cadastro de {nome} realizado com sucesso!")

        elif opcao == "2":
            # Relatório de um aluno específico
            nome = input("\nDigite o nome do aluno: ")
            if nome in alunos:
                dados = alunos[nome]
                exibir_relatorio(nome, dados["notas"], dados["media"], dados["situacao"])
            else:
                print("⚠️ Aluno não encontrado.")

        elif opcao == "3":
            # Relatório de todos os alunos cadastrados
            if alunos:
                for nome, dados in alunos.items():
                    exibir_relatorio(nome, dados["notas"], dados["media"], dados["situacao"])
            else:
                print("⚠️ Nenhum aluno cadastrado ainda.")

        elif opcao == "4":
            # Encerra o programa
            print("\n👋 Saindo do sistema. Até logo!")
            break

        else:
            print("⚠️ Opção inválida. Tente novamente.")

# Executa o programa se este arquivo for o principal
if __name__ == "__main__":
    main()
