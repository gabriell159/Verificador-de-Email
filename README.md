# 📧 Verificador de E-mails (Email Verifier)

Uma aplicação web desenvolvida em **Python** para validação e higienização de listas de e-mails em massa.

> **Contexto:** Este projeto foi desenvolvido para atender uma demanda real da minha empresa, que precisava limpar uma base de dados antiga e reduzir a taxa de rejeição (bounce rate) nas campanhas de marketing.

## 🚀 Funcionalidades

O sistema aceita arquivos **.csv**, **.xlsx** (Excel) e até arquivos de texto **.txt** despadronizados, extraindo e validando os contatos em três níveis:

1.  **Sintaxe:** Verifica se o e-mail segue os padrões da RFC (ex: tem `@`, tem `.com`, não tem caracteres proibidos).
2.  **DNS (MX Record):** Consulta se o domínio do e-mail (ex: `@empresa.com`) realmente existe e tem servidores de e-mail ativos.
3.  **Verificação SMTP:** Simula uma conexão com o servidor para verificar a existência da caixa postal (com tratamento de erros para bloqueios de porta e *greylisting*).

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **Streamlit** (Front-end e Interface)
* **Pandas** (Manipulação de dados e arquivos)
* **DNSPython** (Consultas de servidores MX)
* **Smtplib** (Protocolo de envio de e-mail nativo)
