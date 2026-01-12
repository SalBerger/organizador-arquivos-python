import os
import shutil

# Pasta que será organizada
PASTA_ALVO = input("Digite o caminho da pasta que deseja organizar: ")

# Mapeamento de extensões
TIPOS = {
    "Imagens": [".jpg", ".jpeg", ".png", ".bmp"],
    "PDF": [".pdf"],
    "Compactados": [".zip", ".rar", ".7z"],
    "CAD": [".step", ".stp", ".stl", ".sldprt", ".sldasm"],
    "Outros": []
}

def organizar_arquivos(pasta):
    if not os.path.exists(pasta):
        print("Pasta não existe!")
        return

    for arquivo in os.listdir(pasta):
        caminho_completo = os.path.join(pasta, arquivo)

        if os.path.isfile(caminho_completo):
            nome, extensao = os.path.splitext(arquivo)
            movido = False

            for categoria, extensoes in TIPOS.items():
                if extensao.lower() in extensoes:
                    mover_arquivo(caminho_completo, pasta, categoria)
                    movido = True
                    break

            if not movido:
                mover_arquivo(caminho_completo, pasta, "Outros")

    print("Organização finalizada!")

def mover_arquivo(arquivo, pasta_base, categoria):
    pasta_destino = os.path.join(pasta_base, categoria)

    if not os.path.exists(pasta_destino):
        os.makedirs(pasta_destino)

    shutil.move(arquivo, pasta_destino)

if __name__ == "__main__":
    organizar_arquivos(PASTA_ALVO)
