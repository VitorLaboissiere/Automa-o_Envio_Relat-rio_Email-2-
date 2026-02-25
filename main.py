import os
import pandas as pd
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage


# ================== CONFIGURAÇÕES ==================

CAMINHO_VENDAS = 'projeto3\\Vendas'
ARQUIVO_TABELA = 'projeto3\\tabela_completa.csv'


# ================== LEITURA DOS ARQUIVOS ==================

def criar_tabela_completa(caminho):
    arquivos = os.listdir(caminho)
    tabela = pd.DataFrame()

    for arquivo in arquivos:
        tabela_aux = pd.read_csv(os.path.join(caminho, arquivo))
        tabela = pd.concat([tabela, tabela_aux], ignore_index=True)

    tabela = tabela.sort_values(by='Data', ascending=False)
    tabela.to_csv(ARQUIVO_TABELA, index=False)

    return tabela


# ================== EMAIL ==================

def enviar_email(destinatario, assunto, corpo, tabela_csv):
    load_dotenv()

    email = os.getenv('email')
    senha = os.getenv('senha')

    msg = EmailMessage()
    msg['Subject'] = assunto
    msg['From'] = email
    msg['To'] = destinatario
    msg.set_content(corpo)

    with open(tabela_csv, 'rb') as f:
        msg.add_attachment(
            f.read(),
            maintype='application',
            subtype='octet-stream',
            filename=os.path.basename(tabela_csv)
        )

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(email, senha)
        smtp.send_message(msg)

    print('Email enviado com sucesso!')


# ================== MAIN ==================

def main():
    print('Gerando tabela completa...')
    criar_tabela_completa(CAMINHO_VENDAS)

    print('Enviando email...')
    enviar_email(
        destinatario='va090178@gmail.com',
        assunto='Relatório de Devoluções',
        corpo='Segue em anexo o relatório de devoluções dos produtos.',
        tabela_csv=ARQUIVO_TABELA
    )

    print('Processo finalizado com sucesso.')


if __name__ == "__main__":
    main()