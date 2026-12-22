import sqlite3

NOME_BANCO = "cadastro.db"

def criar_banco() -> bool:
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS pessoas (cod INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, altura REAL NOT NULL);")
            db.commit()
            return True
    except sqlite3.Error as erro:
        print(f"Falha na criação do banco: {erro}")
        return False

def cadastro_em_massa():
    cad_pessoas = [
        ("1", "Gustavo", "1.84"),
        ("2", "Reinaldo", "1.93"),
        ("3", "Luiz", "1.70"),
        ("4", "Elizete", "1.62"),
    ]

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.executemany("INSERT INTO pessoas (cod, nome, altura) VALUES (?, ?, ?)", cad_pessoas)
    except sqlite3.Error as erro:
        print("[ERRO] Falha ao fazer cadastro em massa")


def cadastrar_pessoa() -> bool:
    print("\n ==== NOVO CADASTRO DE PESSOA ====")

    # Leitura e validação de dados
    val_nome = input("Nome: ").strip()
    if not val_nome:
        print("[ERRO] O nome é um campo obrigatorio!")
        return False

    val_altura = input("Altura (metros): ").strip().replace(",", ".")
    if not val_altura:
        print("[ERRO] A altura é um campo obrigatorio!")

    # Cadastro no banco de dados
    try:
        altura = float(val_altura)
        if altura <= 0.30 or altura > 3.0:
            print("[ERRO] Valor incoerente para altura!")
    except ValueError:
        print("[ERRO] A altura precisa ser um número.")
        return False

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("INSERT INTO pessoas (nome, altura) VALUES (?, ?)",(val_nome, val_altura))
            print(f"Cadastro de {val_nome} realizado com sucesso!")
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha no cadastro do banco: {erro}")
        return False



def listar_pessoas() -> bool:
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("SELECT cod, nome, altura FROM pessoas ORDER BY nome;")
            primeiro = cur.fetchone()
            if not primeiro:
                print(f"[AVISO] Nenhuma pessoa foi cadastrada até agora!")
                return True

            print(f"\n" + "=" * 45)
            print(f"{'COD':<6} {'NOME':<28} {'ALTURA':>8}")
            print(f"-" * 45)

            vcod, vnome, valtura = primeiro
            print(f"{vcod:<6} {vnome:<28} {valtura:>8}m")

            for vcod, vnome, valtura in cur:
                print(f"{vcod:<6} {vnome:<28} {valtura:>8}m")

            print(f"\n" + "=" * 45)

            return True

    except sqlite3.Error as erro:
        print(f"[ERRO] falha ao acessar o banco: {erro}")

        return False


def atualizar_pessoa() -> bool:
    print(" --- ATUALIZAR DADOS CADASTRAIS --- ")

    listar_pessoas()

    entrada_cod = input("Informe o código da pessoa a ser alterada:").strip()
    if not entrada_cod.isdigit():
        print("[ERRO] Código invalido")
        return False

    vcod = int(entrada_cod)

    try:
        with



def excluir_pessoa() -> bool:

    print(f"--- EXCLUSÃO DE PESSOAS ---")

    listar_pessoas()

    entrada_cod = input(f"Informe o código da pessoa a excluir: ").strip()
    if not entrada_cod.isdigit():
        print("[ERRO] Código invalido")
        return False

    vcod = int(entrada_cod)

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("SELECT nome, altura FROM pessoas WHERE cod = ?;", (vcod,))
            pessoa = cur.fetchone()

            if not pessoa:
                print(f"[ERRO] Pessoa com código {vcod} não encontrada.")
                return False

            vnome, valtura = pessoa

            print(f"\n Encontrei o registro {vnome} com {valtura:.2f} m de altura.")

            conf = input("Tem certeza que deseja excluir? [S/N] ")

            if conf != "S":
                print("[AVISO] Exclusão foi cancelada")
                return True

            cur.execute("DELETE FROM pessoas WHERE cod = ?;", (vcod,))
            print(f"[AVISO] Acabei de excluir os dados de {vnome}")
            return True

    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao excluir: {erro}")
        return False



def buscar_pessoa_por_nome() -> bool:
    print("\n --- BUSCA DE PESSOA POR NOME ---")

    termo = input("Digite o nome (ou parte dele) para buscar: ")

    if not termo:
        print("[AVISO] Nenhum termo foi informado")
        return False

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("SELECT cod, nome, altura FROM pessoas WHERE nome LIKE ? ORDER BY nome;",(f"%{termo}%",))

            primeiro = cur.fetchone()
            if not primeiro:
                print(f"[AVISO] Nenhuma pessoa foi encontrada com '{termo}'.")
                return True

            print(f"\n" + "=" * 45)
            print(f"{'COD':<6} {'NOME':<28} {'ALTURA':>8}")
            print(f"-" * 45)

            vcod, vnome, valtura = primeiro
            print(f"{vcod:<6} {vnome:<28} {valtura:>8}m")

            for vcod, vnome, valtura in cur:
                print(f"{vcod:<6} {vnome:<28} {valtura:>8}m")

            print(f"\n" + "=" * 45)

            return True

    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao buscar no banco: {erro}")
        return False



