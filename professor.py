import alunos  # importa o módulo alunos.py
import subprocess

def calcular_resultado(np1, np2, pim):
    try:
        resultado = subprocess.run(
            ["./calculo_media.exe"],           # executável C
            input=f"{np1} {np2} {pim}\n",      # envia as notas via stdin
            text=True,
            capture_output=True,
            check=True
        )
        return resultado.stdout.strip()
    except Exception as e:
        return f"Erro ao calcular: {e}"

def login_professor():
    print("=== Login do Professor ===")
    email = input("E-mail (deve terminar com @prof.com): ").strip()
    senha = input("Senha: ").strip()

    if not email.endswith("@prof.com"):
        print("❌ E-mail inválido! Deve terminar com @prof.com")
        return False
    if senha != "123456":
        print("❌ Senha incorreta!")
        return False
    print("✅ Login realizado com sucesso!\n")
    return True

def menu_professor():
    while True:
        print("\n--- Painel do Professor ---")
        print("1 - Listar alunos")
        print("2 - Inserir notas (NP1, NP2, PIM)")
        print("3 - Inserir novo aluno")
        print("4 - Atualizar nome de aluno")
        print("5 - Deletar aluno")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == '1':
            alunos.listar()
        elif opcao == '2':
            alunos.inserir_notas()
        elif opcao == '3':
            alunos.inserir()
        elif opcao == '4':
            alunos.atualizar()
        elif opcao == '5':
            alunos.deletar()
        elif opcao == '0':
            print("Saindo...")
            break
        else:
            print("⚠️ Opção inválida!")


if __name__ == "__main__":
    if login_professor():
        menu_professor()