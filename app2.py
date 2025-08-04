import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep
import urllib
contatos_df = pd.read_excel("Book (final).xlsx")

navegador = webdriver.Chrome()
navegador.get("https://web.whatsapp.com/")

while len(navegador.find_elements(By.ID, "side")) < 1:
    sleep(10)

continuar = navegador.find_elements(By.XPATH, '//*[@id="app"]/div/span[2]/div/div/div/div/div/div/div[2]/div/button')
if len(continuar) > 0:
    botao_continuar = navegador.find_element(By.XPATH, '//*[@id="app"]/div/span[2]/div/div/div/div/div/div/div[2]/div/button')
    sleep(2)
    botao_continuar.click()
for i, vencimento in enumerate(contatos_df['vencimento']):
    try:
        pessoa = contatos_df.loc[i,"nome"]
        numero = contatos_df.loc[i,"telefone"]
        texto = urllib.parse.quote(f'Olá {pessoa}, seu boleto vence no dia {vencimento.strftime("%d/%m/%Y")}.')
        link = f"https://web.whatsapp.com/send?phone={numero}&text={texto}"
        navegador.get(link)
        while len(navegador.find_elements(By.ID, "side")) < 1:
            sleep(10)      
        navegador.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div/div[3]/div/p').send_keys(Keys.ENTER)
        sleep(10)

    except Exception as e:
        print(f'Não foi possível enviar para {pessoa}: {e}')
        with open('erros.csv', 'a', encoding='utf-8') as arquivo:
            arquivo.write(f'{pessoa}, {numero}\n')

