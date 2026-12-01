import time
from datetime import UTC, datetime, timedelta

from jose import jwt

from app.utils.data_utils import agora, expiracao_jwt, fuso_brasil
from app.utils.seguranca_utils import ALGORITMO, CHAVE_SECRETA, criar_token_sessao


def test_agora_e_horario_de_brasilia_independente_do_fuso_do_servidor():
    # Calculado a partir do UTC, não do relógio local: no CI (e no servidor) o fuso é UTC.
    esperado = datetime.now(UTC).astimezone(fuso_brasil).replace(tzinfo=None)

    momento = agora()

    assert momento.tzinfo is None
    assert abs(momento - esperado) < timedelta(seconds=5)


def test_expiracao_jwt_conta_a_partir_do_instante_atual():
    exp = expiracao_jwt(timedelta(minutes=60))

    assert abs(exp - (time.time() + 3600)) < 5


def test_token_de_sessao_expira_em_uma_hora():
    dados = jwt.decode(criar_token_sessao(1), CHAVE_SECRETA, algorithms=[ALGORITMO])

    assert abs(dados["exp"] - (time.time() + 3600)) < 5
