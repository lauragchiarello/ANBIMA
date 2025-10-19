from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import date, timedelta
from time import sleep
import os
import requests
from urllib.parse import urlparse

# Inicializa navegador
navegador = webdriver.Chrome()
navegador.get('https://www.anbima.com.br/pt_br/informar/taxas-de-titulos-publicos.htm')
navegador.maximize_window()

# Espera e muda para o iframe
iframe = WebDriverWait(navegador, 10).until(
    EC.presence_of_element_located((By.TAG_NAME, "iframe"))
)
navegador.switch_to.frame(iframe)

# Campo de data
campo_data = WebDriverWait(navegador, 10).until(
    EC.presence_of_element_located((By.XPATH, '//input[@class="form_data"]'))
)
campo_data.clear()
sleep(1)
data_ontem = (date.today() - timedelta(days=1)).strftime("%d-%m-%Y")
campo_data.send_keys(data_ontem)
sleep(1)

# Botão Consultar
botao_consultar = WebDriverWait(navegador, 20).until(
    EC.presence_of_element_located((By.XPATH, '//img[@name="Consultar"]'))
)
navegador.execute_script("arguments[0].click();", botao_consultar)

# Espera a tabela ser renderizada
links = WebDriverWait(navegador, 30).until(
    EC.presence_of_all_elements_located((By.XPATH, '//a[@class="linkinterno"]'))
)

# Cria pasta para salvar os arquivos
pasta_download = "downloads_anbima"
os.makedirs(pasta_download, exist_ok=True)

# Itera pelos links e baixa somente arquivos .xls ou .xlsx
for i, link in enumerate(links, start=1):
    url = link.get_attribute("href")
    
    # Filtra apenas arquivos XLS/XLSX
    if not url.lower().endswith((".xls", ".xlsx")):
        print(f"❌ Ignorando link que não é XLS/XLSX: {url}")
        continue

    # Tenta obter o nome original do arquivo
    caminho = urlparse(url).path
    nome_arquivo = os.path.basename(caminho)
    
    if not nome_arquivo:
        nome_arquivo = f"arquivo_{i}.xls"
    
    caminho_arquivo = os.path.join(pasta_download, nome_arquivo)

    print(f"Baixando {url} ...")
    try:
        resposta = requests.get(url, timeout=20)
        resposta.raise_for_status()
        with open(caminho_arquivo, "wb") as f:
            f.write(resposta.content)
        print(f"✔ Arquivo salvo como: {caminho_arquivo}\n")
    except Exception as e:
        print(f"❌ Falha ao baixar {url}: {e}")

print("✅ Todos os arquivos XLS/XLSX válidos foram baixados com sucesso!")
