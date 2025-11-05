import tkinter as tk
from tkinter import messagebox, simpledialog
import alunos
import subprocess

# ---------- Cores e Estilos ----------
COR_FUNDO = "#f2f2f2"
COR_TITULO = "#2c3e50"
COR_BOTAO = "#2980b9"
COR_TEXTO_BOTAO = "white"
COR_FRAME = "#ecf0f1"

# ---------- Função de Login ----------
def tela_login():
    def validar_login():
        email = entry_email.get().strip()
        senha = entry_senha.get().strip()

        if email.endswith("@prof.com") and senha == "123456":
            messagebox.showinfo("Login", "✅ Login realizado com sucesso!")
            janela_login.destroy()
            painel_professor()
        else:
            messagebox.showerror("Erro", "❌ E-mail ou senha incorretos!")

    janela_login = tk.Tk()
    janela_login.title("Login do Professor")
    janela_login.geometry("400x280")
    janela_login.config(bg=COR_FUNDO)

    frame_login = tk.Frame(janela_login, bg=COR_FRAME, padx=20, pady=20, relief="groove", bd=2)
    frame_login.pack(pady=40)

    tk.Label(frame_login, text="Acesso do Professor", font=("Arial", 14, "bold"), bg=COR_FRAME, fg=COR_TITULO).pack(pady=10)
    tk.Label(frame_login, text="E-mail:", bg=COR_FRAME).pack(anchor="w")
    entry_email = tk.Entry(frame_login, width=30)
    entry_email.pack(pady=5)

    tk.Label(frame_login, text="Senha:", bg=COR_FRAME).pack(anchor="w")
    entry_senha = tk.Entry(frame_login, show="*", width=30)
    entry_senha.pack(pady=5)

    tk.Button(frame_login, text="Entrar", command=validar_login, bg=COR_BOTAO, fg=COR_TEXTO_BOTAO, width=20).pack(pady=15)

    janela_login.mainloop()

# ---------- Painel Principal ----------
def painel_professor():
    janela = tk.Tk()
    janela.title("Painel do Professor")
    janela.geometry("600x450")
    janela.config(bg=COR_FUNDO)

    # --- Cabeçalho ---
    header_frame = tk.Frame(janela, bg=COR_BOTAO, pady=10)
    header_frame.pack(fill="x")

    tk.Label(header_frame, text="Painel do Professor", font=("Arial", 16, "bold"), bg=COR_BOTAO, fg="white").pack()

    # --- Área de Conteúdo ---
    content_frame = tk.Frame(janela, bg=COR_FUNDO, pady=10)
    content_frame.pack(expand=True, fill="both")

    # --- Frame de Botões ---
    botoes_frame = tk.LabelFrame(content_frame, text="Gerenciar Alunos", bg=COR_FRAME, padx=20, pady=20, font=("Arial", 11, "bold"), fg=COR_TITULO)
    botoes_frame.pack(padx=20, pady=20, fill="both", expand=True)

    # Funções internas (ações dos botões)
    def listar_alunos():
        lista = alunos.carregar_alunos()
        texto = ""
        for a in lista:
            np1 = a.get("NP1", "N/A")
            np2 = a.get("NP2", "N/A")
            pim = a.get("PIM", "N/A")
            texto += f"RA: {a['RA']} | Nome: {a['nome']} | NP1: {np1} | NP2: {np2} | PIM: {pim}\n"
        messagebox.showinfo("Lista de Alunos", texto if texto else "Nenhum aluno cadastrado.")

    def inserir_aluno():
        ra = simpledialog.askstring("Novo Aluno", "Digite o RA:")
        nome = simpledialog.askstring("Novo Aluno", "Digite o nome do aluno:")
        if ra and nome:
            alunos_lista = alunos.carregar_alunos()
            if any(a["RA"] == ra for a in alunos_lista):
                messagebox.showerror("Erro", "RA já cadastrado!")
                return
            novo = {"RA": ra, "nome": nome, "habilitado": True, "NP1": None, "NP2": None, "PIM": None}
            alunos_lista.append(novo)
            alunos.salvar_alunos(alunos_lista)
            messagebox.showinfo("Sucesso", f"Aluno {nome} cadastrado!")

    def inserir_notas():
        ra = simpledialog.askstring("Inserir Notas", "Digite o RA do aluno:")
        if not ra:
            return
        alunos_lista = alunos.carregar_alunos()
        for a in alunos_lista:
            if a["RA"] == ra:
                try:
                    np1 = float(simpledialog.askstring("Notas", "Digite a nota da NP1:"))
                    np2 = float(simpledialog.askstring("Notas", "Digite a nota da NP2:"))
                    pim = float(simpledialog.askstring("Notas", "Digite a nota do PIM:"))
                    a["NP1"], a["NP2"], a["PIM"] = np1, np2, pim
                    alunos.salvar_alunos(alunos_lista)

                    resultado = subprocess.run(
                        ["./calculo_media.exe"],
                        input=f"{np1} {np2} {pim}",
                        text=True,
                        capture_output=True
                    ).stdout.strip()

                    messagebox.showinfo("Resultado",
                        f"✅ Notas inseridas com sucesso!\n📊 Situação: {resultado}")
                    return
                except ValueError:
                    messagebox.showerror("Erro", "Notas inválidas.")
                    return
        messagebox.showerror("Erro", "RA não encontrado!")

    def atualizar_aluno():
        ra = simpledialog.askstring("Atualizar", "Digite o RA do aluno:")
        alunos_lista = alunos.carregar_alunos()
        for a in alunos_lista:
            if a["RA"] == ra:
                novo_nome = simpledialog.askstring("Atualizar", "Digite o novo nome:")
                a["nome"] = novo_nome
                alunos.salvar_alunos(alunos_lista)
                messagebox.showinfo("Sucesso", "Nome atualizado!")
                return
        messagebox.showerror("Erro", "RA não encontrado!")

    def deletar_aluno():
        ra = simpledialog.askstring("Deletar", "Digite o RA do aluno a excluir:")
        alunos_lista = alunos.carregar_alunos()
        for a in alunos_lista:
            if a["RA"] == ra:
                alunos_lista.remove(a)
                alunos.salvar_alunos(alunos_lista)
                messagebox.showinfo("Sucesso", "Aluno deletado!")
                return
        messagebox.showerror("Erro", "RA não encontrado!")

    # --- Botões dentro do Frame ---
    botoes = [
        ("📋 Listar Alunos", listar_alunos),
        ("📝 Inserir Notas", inserir_notas),
        ("➕ Novo Aluno", inserir_aluno),
        ("✏️ Atualizar Aluno", atualizar_aluno),
        ("🗑️ Deletar Aluno", deletar_aluno),
        ("🚪 Sair", janela.destroy)
    ]

    for texto, comando in botoes:
        tk.Button(botoes_frame, text=texto, command=comando,
                  width=25, bg=COR_BOTAO, fg=COR_TEXTO_BOTAO,
                  font=("Arial", 10, "bold"), relief="raised").pack(pady=5)

    # --- Rodapé ---
    footer = tk.Label(janela, text="Sistema Acadêmico com IA - UNIP", bg=COR_FUNDO, fg="#7f8c8d", font=("Arial", 9, "italic"))
    footer.pack(side="bottom", pady=8)

    janela.mainloop()

# ---------- Execução Principal ----------
if __name__ == "__main__":
    tela_login()
