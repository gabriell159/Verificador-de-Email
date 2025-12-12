import streamlit as st
import pandas as pd
import dns.resolver
import smtplib
import socket
import re
import time

st.set_page_config(page_title="Validador Hardcore", page_icon="🕵️")


def verificar_email_profundo(email):
    regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(regex, str(email)):
        return "Inválido (Formato)"

    dominio = email.split('@')[1]

    try:
        records = dns.resolver.resolve(dominio, 'MX')
        mx_record = str(records[0].exchange)

        server = smtplib.SMTP(timeout=3)
        server.set_debuglevel(0)

        server.connect(mx_record)
        server.helo(server.local_hostname)

        server.mail('test@example.com')
        code, message = server.rcpt(email)
        server.quit()

        if code == 250:
            return "✅ Existente (Confirmado)"
        elif code == 550:
            return "❌ Inexistente (Usuário não encontrado)"
        else:
            return f"❓ Incerto (Resposta: {code})"

    except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN):
        return "❌ Inválido (Domínio não existe)"
    except smtplib.SMTPServerDisconnected:
        return "⚠️ Bloqueio (Servidor recusou conexão)"
    except socket.error:
        return "⚠️ Erro de Conexão (Porta 25 Bloqueada?)"
    except Exception as e:
        return f"Erro: {str(e)}"


st.title("🕵️ Validador de Email ")
st.warning("Nota: Se der 'Erro de Conexão', sua internet pode estar bloqueando a porta 25.")

arquivo = st.file_uploader("Suba sua lista (CSV/Excel/TXT)", type=["csv", "xlsx", "txt"])

if arquivo:
    if arquivo.name.endswith('.txt'):
        conteudo = arquivo.getvalue().decode("utf-8")
        emails = list(set(re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', conteudo)))
        df = pd.DataFrame(emails, columns=['email'])
    elif arquivo.name.endswith('.csv'):
        df = pd.read_csv(arquivo)
    else:
        df = pd.read_excel(arquivo)

    if 'email' not in df.columns:
        df.columns = ['email'] + list(df.columns[1:])

    st.write(f"Emails carregados: {len(df)}")

    if st.button("Iniciar Verificação Profunda"):
        barra = st.progress(0)
        status_text = st.empty()
        resultados = []

        for i, row in df.iterrows():
            email = row['email']
            status_text.text(f"Testando conexão com: {email}...")

            res = verificar_email_profundo(email)
            resultados.append(res)

            barra.progress((i + 1) / len(df))
            time.sleep(0.1)

        df['Status'] = resultados
        st.success("Teste finalizado")
        st.dataframe(df)