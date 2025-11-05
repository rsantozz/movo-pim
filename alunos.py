import os
import json
import subprocess


ARQUIVO = "alunos.json"

def carregar_alunos():
    """Lê o arquivo JSON e retorna a lista de alunos"""
    if not os.path.exists(ARQUIVO):
        # Cria arquivo novo com lista vazia
        with open(ARQUIVO, "w", encoding="utf-8") as f:
            json.dump([], f)
        return []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            conteudo = f.read().strip()
            if not conteudo:
                # Se o arquivo estiver vazio, recomeça do zero
                return []
            return json.loads(conteudo)
    except (json.JSONDecodeError, FileNotFoundError):
        print("⚠️ Erro ao ler o arquivo. Criando novo arquivo...")
        with open(ARQUIVO, "w", encoding="utf-8") as f:
            json.dump([], f)
        return []
def salvar_alunos(alunos):
    """Salva a lista de alunos no arquivo JSON"""
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(alunos, f, indent=4, ensure_ascii=False)


def inserir():
    """Insere um novo aluno"""
    ra = input("Digite o RA: ").strip()
    if not ra:
        print("⚠️ RA não pode ser vazio.")
        return

    alunos = carregar_alunos()

    if any(a["RA"] == ra and a["habilitado"] for a in alunos):
        print("❌ O RA já existe e não pode ser cadastrado.")
        return

    nome = input("Digite o nome do aluno: ").strip()
    if not nome:
        print("⚠️ Nome não pode ser vazio.")
        return

    novo = {
        "RA": ra,
        "nome": nome,
        "habilitado": True,
        "notas": {"NP1": None, "NP2": None, "PIM": None}
    }

    alunos.append(novo)
    salvar_alunos(alunos)
    print("✅ Aluno cadastrado com sucesso!")

def inserir_notas():
    alunos = carregar_alunos()
    if not alunos:
        print("Nenhum aluno cadastrado ainda.")
        return

    ra = input("Digite o RA do aluno para inserir notas: ")

    for aluno in alunos:
        if aluno["RA"] == ra:
            try:
                aluno["NP1"] = float(input("Digite a nota da NP1: "))
                aluno["NP2"] = float(input("Digite a nota da NP2: "))
                aluno["PIM"] = float(input("Digite a nota do PIM: "))

                salvar_alunos(alunos)
                print(f"✅ Notas inseridas com sucesso para {aluno['nome']}!")

                # --- Executa o programa em C para calcular média ---
                resultado = subprocess.run(
                    ["./output/calculo_media.exe"],
                    input=f"{aluno['NP1']} {aluno['NP2']} {aluno['PIM']}",
                    text=True,
                    capture_output=True
                )

                print(f"📊 Situação final: {resultado.stdout.strip()}")
            except ValueError:
                print("❌ As notas devem ser números válidos.")
            return

    print("❌ RA não encontrado.")
    
def calcular_resultado(np1, np2, pim):
    # Chama o programa C e passa as notas
    resultado = subprocess.run(
        ["./calculo_media.exe"],             # executável C
        input=f"{np1} {np2} {pim}",          # notas enviadas como texto
        text=True,
        capture_output=True
    )
    return resultado.stdout.strip()          # Retorna o texto ("Aprovado" etc.)


    print("❌ RA não encontrado.")
def listar():
    alunos = carregar_alunos()
    if not alunos:
        print("Nenhum aluno cadastrado ainda.")
        return

    print("\n--- Lista de Alunos ---")
    for aluno in alunos:
        np1 = aluno.get("NP1", "N/A")
        np2 = aluno.get("NP2", "N/A")
        pim = aluno.get("PIM", "N/A")
        print(f"RA: {aluno['RA']} | Nome: {aluno['nome']} | NP1: {np1} | NP2: {np2} | PIM: {pim}")

def atualizar():
    alunos = carregar_alunos()
    if not alunos:
        print("Nenhum aluno cadastrado ainda.")
        return

    ra = input("Digite o RA do aluno que deseja atualizar: ")
    for aluno in alunos:
        if aluno["RA"] == ra:
            novo_nome = input("Digite o novo nome do aluno: ")
            aluno["nome"] = novo_nome
            salvar_alunos(alunos)
            print(f"✅ Nome do aluno {ra} atualizado com sucesso!")
            return

    print("❌ RA não encontrado.")
def deletar():
    alunos = carregar_alunos()
    if not alunos:
        print("Nenhum aluno cadastrado ainda.")
        return

    ra = input("Digite o RA do aluno que deseja deletar: ")
    for aluno in alunos:
        if aluno["RA"] == ra:
            alunos.remove(aluno)
            salvar_alunos(alunos)
            print(f"✅ Aluno com RA {ra} removido com sucesso!")
            return

    print("❌ RA não encontrado.")
