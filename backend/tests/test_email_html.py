"""Versão HTML dos e-mails: banner, botão com o link e texto dos usuários escapado."""

import re

from app.models import Usuario
from app.utils import email_utils
from app.utils.data_utils import agora

SENHA = "senha1234"


def _cadastrar(api, email, nome, papel="cliente"):
    api.post("/conta/sair")
    return api.post(
        "/conta/cadastro",
        json={"nome": nome, "email": email, "senha": SENHA, "aceite_termos": True, "papel": papel},
    ).json()


def _link_do_botao(html: str) -> str:
    return re.search(r'<a href="([^"]+)"', html).group(1)


class TestMontarHtml:
    def test_tem_marca_titulo_e_botao_com_o_link(self):
        html = email_utils.montar_html("Título", ["Olá."], "Abrir", "https://mitra.test/x?a=1&b=2")

        assert "Mitra" in html
        assert "Título" in html
        assert ">Abrir</a>" in html
        assert _link_do_botao(html) == "https://mitra.test/x?a=1&amp;b=2"

    def test_escapa_o_texto_recebido(self):
        html = email_utils.montar_html(
            "<b>t</b>", ["<script>alert(1)</script>"], "Ok", "https://mitra.test", destaques=["<i>"]
        )

        assert "<script>" not in html
        assert "&lt;script&gt;" in html
        assert "&lt;b&gt;t&lt;/b&gt;" in html
        assert "&lt;i&gt;" in html

    def test_endereco_no_rodape_e_opcional(self):
        com = email_utils.montar_html("T", [], "Ok", "https://mitra.test/rodape")
        sem = email_utils.montar_html(
            "T", [], "Ok", "https://mitra.test/rodape", mostrar_link=False
        )

        assert "O botão não abre?" in com
        assert "O botão não abre?" not in sem

    def test_convite_para_responder_so_com_suporte_configurado(self, monkeypatch):
        monkeypatch.delenv("EMAIL_SUPORTE", raising=False)
        assert "responda este e-mail" not in email_utils.montar_html("T", [], "Ok", "https://x")

        monkeypatch.setenv("EMAIL_SUPORTE", "suporte@mitra.test")
        assert "responda este e-mail" in email_utils.montar_html("T", [], "Ok", "https://x")


class TestEmailsComHtml:
    def test_confirmacao_tem_botao_para_o_mesmo_link_do_texto(self, api, emails):
        _cadastrar(api, "ana@test.com", "Ana Lima")

        email = emails[0]
        link_texto = re.search(r"\S+/verificar-email\?token=\S+", email["corpo"]).group(0)
        assert "Clique aqui para confirmar sua conta" in email["html"]
        assert _link_do_botao(email["html"]) == link_texto
        assert "Olá, Ana Lima." in email["html"]

    def test_redefinicao_de_senha_tem_botao(self, api, emails):
        _cadastrar(api, "bia@test.com", "Bia")
        emails.clear()

        api.post("/conta/senha/esqueci", json={"email": "bia@test.com"})

        assert "Escolher uma nova senha" in emails[0]["html"]
        assert "/redefinir-senha?token=" in _link_do_botao(emails[0]["html"])

    def test_aviso_escapa_a_mensagem_e_leva_para_a_conversa(self, api, sessao, emails):
        pedro = _cadastrar(api, "pedro@test.com", "Pedro Alves", "prestador")
        _cadastrar(api, "cris@test.com", "Cris Souza")
        for u in sessao.query(Usuario):
            u.email_verificado_em = agora()
        sessao.commit()
        emails.clear()

        idconversa = api.post(
            "/conversas", json={"idprestador": pedro["idusuario"], "texto": "Oi <b>Pedro</b>"}
        ).json()["idconversa"]

        html = emails[0]["html"]
        assert "Cris Souza entrou em contato pelo Mitra" in html
        assert "&lt;b&gt;Pedro&lt;/b&gt;" in html
        assert "<b>Pedro</b>" not in html
        assert ">Ver a conversa</a>" in html
        assert _link_do_botao(html).endswith(f"/mensagens/{idconversa}")
