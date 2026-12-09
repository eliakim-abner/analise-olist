import os
import shutil
import kagglehub
import pandas as pd

# 1. Defina a pasta ANTES de usá-la
pasta_destino = r"C:\Users\bruno.bertozzi\Documents\Meus Projetos\analise-olist\dados_olist"

# 2. Verifica se a pasta já existe e tem arquivos antes de baixar
if os.path.exists(pasta_destino) and len(os.listdir(pasta_destino)) > 0:
  print("Os arquivos já existem na pasta! Pulando o download...")
else:
  print("Iniciando o download...")
  # 3. Nome correto da função e do dataset (olistbr e brazilian com 'z')
  path_cache = kagglehub.dataset_download("olistbr/brazilian-ecommerce")

  os.makedirs(pasta_destino, exist_ok=True)

  for arquivo in os.listdir(path_cache):
    origem = os.path.join(path_cache, arquivo)
    destino = os.path.join(pasta_destino, arquivo)
    shutil.move(origem, destino)  # move e já apaga do cache

  shutil.rmtree(path_cache)  # remove a pasta vazia do cache
  print(f"Arquivos movidos para {pasta_destino}")

# 4. Imprime a lista completa 'arquivos' (no plural)
arquivos = os.listdir(pasta_destino)
print("Arquivos disponíveis na pasta de destino:", arquivos)