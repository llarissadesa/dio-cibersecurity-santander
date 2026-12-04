import os
from cryptography.fernet import Fernet

with open("chave.key", "rb") as arquivo_chave:
    chave = arquivo_chave.read()

pasta_alvo = "arquivos_teste"
arquivos = []

for raiz, _, nomes_arquivos in os.walk(pasta_alvo):
    for nome in nomes_arquivos:
        arquivos.append(os.path.join(raiz, nome))

fernet = Fernet(chave)
for caminho in arquivos:
    with open(caminho, "rb") as arquivo:
        conteudo_criptografado = arquivo.read()
    conteudo_original = fernet.decrypt(conteudo_criptografado)
    with open(caminho, "wb") as arquivo:
        arquivo.write(conteudo_original)

print("Arquivos restaurados com sucesso!")