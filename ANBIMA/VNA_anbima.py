from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import date, timedelta
from time import sleep
import pandas as pd

navegador = webdriver.Chrome()
navegador.get('https://www.anbima.com.br/pt_br/informar/valor-nominal-atualizado.htm')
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
botao_consultar = navegador.find_element(By.XPATH, '//img[@name="Consultar"]')
botao_consultar.click()

# Espera a tabela aparecer
tabela = WebDriverWait(navegador, 30).until(
    EC.presence_of_element_located((By.TAG_NAME, "table"))
)


# Espera a tabela ser rederizada em JS
#tabela = WebDriverWait(navegador, 30).until(
#   EC.presence_of_element_located((By.TAG_NAME, "table"))
#)

# Lista todos os <td> da tabela
#tds = tabela.find_elements(By.TAG_NAME, "td")

#print(f"Total de TDs encontrados: {len(tds)}")
#for i, td in enumerate(tds, start=1):
#    print(f"{i}: {td.get_attribute('textContent').strip()}")



# Captura apenas o 15º <td>
valor_ntnb = navegador.find_element(By.XPATH, "(//table//td)[15]").get_attribute("textContent").strip()
valor_lft = navegador.find_element(By.XPATH,"(//table//td)[38]").get_attribute("textContent").strip()
print("Valor nominal atualizado:", valor_ntnb)
print("Valor nominal atualizado:", valor_lft)

sleep(1)
navegador.quit()


#selecionar os dados para colocar na planilha
df = pd.DataFrame({
    "Data": [data_ontem],
    "Valor NTN-B": [valor_ntnb],
    "Valor LFT": [valor_lft]
})

# Salvar em Excel
df.to_excel("valor_nominal.xlsx", index=False)

print("Dados salvos com sucesso!")