import os
from email.message import EmailMessage
from html import escape

import aiosmtplib

# Cores do design system (frontend/src/style.css), repetidas aqui porque e-mail
# só aceita CSS inline.
_OURO, _TINTA, _TINTA_SUAVE, _APAGADO = "#c89b3c", "#171614", "#4a4744", "#8c8880"
_FUNDO, _REGUA, _OURO_TINTA = "#f5f3ee", "#e4e0d3", "#5a4210"
_FONTE = "Helvetica,Arial,sans-serif"


def _texto_html(texto: str) -> str:
    """Escapa o texto e troca quebras de linha por <br>."""
    return escape(texto).replace("\n", "<br>")


def montar_html(
    titulo: str,
    paragrafos: list[str],
    botao: str,
    link: str,
    *,
    destaques: list[str] | None = None,
    nota: str | None = None,
    rodape: str | None = None,
    mostrar_link: bool = True,
) -> str:
    """Versão HTML dos e-mails: banner com a marca, texto, botão com o link e rodapé.

    Layout em tabelas e CSS inline, que é o que Gmail e Outlook respeitam. Todo texto
    recebido é escapado (nomes e mensagens vêm dos usuários).
    """
    p = f"margin:0 0 14px;font-size:15px;line-height:1.6;color:{_TINTA_SUAVE};"
    corpo = "".join(f'<p style="{p}">{_texto_html(t)}</p>' for t in paragrafos)
    corpo += "".join(
        f'<div style="margin:0 0 10px;padding:12px 16px;background:{_FUNDO};border-radius:8px;'
        f'font-size:14px;line-height:1.55;color:{_TINTA};">{_texto_html(d)}</div>'
        for d in destaques or []
    )
    if nota:
        nota = (
            f'<p style="margin:0;font-size:13px;line-height:1.6;color:{_APAGADO};">'
            f"{_texto_html(nota)}</p>"
        )

    linhas_rodape = []
    if mostrar_link:
        linhas_rodape.append(
            "O botão não abre? Copie e cole no navegador:<br>"
            f'<span style="color:{_OURO_TINTA};word-break:break-all;">{escape(link)}</span>'
        )
    if rodape:
        linhas_rodape.append(_texto_html(rodape))
    assinatura = "Mitra · piloto em Rio Grande, RS"
    if os.getenv("EMAIL_SUPORTE"):  # o Reply-To só existe com suporte configurado
        assinatura += " · Dúvidas: responda este e-mail."
    linhas_rodape.append(assinatura)
    rodape_html = '<div style="margin-top:10px;"></div>'.join(linhas_rodape)

    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body style="margin:0;padding:0;background:{_FUNDO};">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{_FUNDO};">
<tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"
 style="max-width:560px;background:#ffffff;border:1px solid {_REGUA};border-radius:14px;overflow:hidden;">
<tr><td style="background:{_OURO};padding:22px 32px;">
<span style="font-family:'Josefin Sans',{_FONTE};font-size:24px;font-weight:700;color:{_TINTA};">
<span style="font-size:22px;">&#9670;</span>&nbsp;Mitra</span>
<div style="font-family:{_FONTE};font-size:12px;color:{_OURO_TINTA};margin-top:4px;">
Serviços locais, ordenados pela reputação</div>
</td></tr>
<tr><td style="padding:32px;font-family:{_FONTE};color:{_TINTA};">
<div style="font-size:20px;font-weight:700;margin-bottom:16px;">{escape(titulo)}</div>
{corpo}
<table role="presentation" cellpadding="0" cellspacing="0" style="margin:24px 0;">
<tr><td style="background:{_TINTA};border-radius:8px;">
<a href="{escape(link)}" style="display:inline-block;padding:14px 26px;font-size:15px;
font-weight:700;color:#ffffff;text-decoration:none;">{escape(botao)}</a>
</td></tr></table>
{nota or ""}
</td></tr>
<tr><td style="padding:18px 32px;border-top:1px solid {_REGUA};background:#faf8f3;
font-family:{_FONTE};font-size:12px;line-height:1.6;color:{_APAGADO};">{rodape_html}</td></tr>
</table>
</td></tr></table>
</body></html>"""


async def enviar_email(
    para: str, assunto: str, corpo_texto: str, corpo_html: str | None = None
) -> None:
    """Envia um e-mail via SMTP. Feita para rodar em BackgroundTasks: nunca levanta.

    Sem SMTP_HOST configurado (desenvolvimento e testes), só imprime o e-mail no log.
    A configuração é lida a cada envio, então mudanças no ambiente valem sem reiniciar.
    """
    host = os.getenv("SMTP_HOST")
    if not host:
        print(
            f"[e-mail não enviado: SMTP_HOST vazio] Para: {para} | {assunto}\n{corpo_texto}",
            flush=True,
        )
        return

    usuario_smtp = os.getenv("SMTP_USER") or None
    mensagem = EmailMessage()
    # O Gmail (e a maioria dos provedores) só aceita como remetente a própria conta.
    mensagem["From"] = (
        os.getenv("SMTP_FROM")
        or (f"Mitra <{usuario_smtp}>" if usuario_smtp else None)
        or "Mitra <nao-responda@mitra.local>"
    )
    mensagem["To"] = para
    mensagem["Subject"] = assunto
    if suporte := os.getenv("EMAIL_SUPORTE"):
        mensagem["Reply-To"] = suporte
    mensagem.set_content(corpo_texto)
    if corpo_html:
        mensagem.add_alternative(corpo_html, subtype="html")

    porta = int(os.getenv("SMTP_PORT", "587"))
    try:
        await aiosmtplib.send(
            mensagem,
            hostname=host,
            port=porta,
            username=usuario_smtp,
            password=os.getenv("SMTP_PASSWORD") or None,
            # 465 = TLS direto; nas outras portas o aiosmtplib faz STARTTLS se o servidor oferecer.
            use_tls=porta == 465,
            timeout=15,
        )
    except Exception as e:
        print(f"Falha ao enviar e-mail para {para}: {e!r}", flush=True)
