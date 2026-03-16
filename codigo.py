import pyautogui;
import time
import pandas
pyautogui.PAUSE = 0.5

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

#entra no opera
pyautogui.press("win")
pyautogui.write("opera")
pyautogui.press("enter")
#entra no site de loguin
pyautogui.write(link)
pyautogui.press("enter")

time.sleep(3)

#clica nos campos de e-mail e senha
pyautogui.click(x=830, y=402)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab")
pyautogui.write("senhafoda")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(2)

#Abrir a base de dados (Excel)
tabela = pandas.read_csv("produtos.csv")
print(tabela.info())

tabela["obs"] = tabela["obs"].replace("nan",pandas.NA)
print(tabela.info())


for linha in tabela.index:

    #Clicar e acessar os campos de cadastro
    pyautogui.click(x=764, y=279)#clica no campo do código
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

    #marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    #tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    #categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    #preco_unitario
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    #custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    #observação
    obs = tabela.loc[linha, "obs"]
    print(obs)
    if pandas.notna(obs):
        
            pyautogui.write(obs)
    pyautogui.press("tab")

    #clica no botão de enviar para cadastrar
    pyautogui.press("enter")

    #voltar para o inicio
    pyautogui.scroll(1000)

    time.sleep(0.1)

