# Assinatura: Allan da costa araujo
# Módulo de cálculo de ICMS: contém funções puras para calcular
# bases de cálculo, imposto e valores isentos, com e sem redução.
# Assinatura: Allan da costa araujo

from typing import Dict
from src.calculo.arredondamento import aplicar_se_necessario


def _br_currency(value: float) -> str:
    """
    Converte um número para formato monetário brasileiro.
    Exemplo: 1234.56 -> 'R$ 1.234,56'
    """
    s = f"{value:,.2f}"
    s = s.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {s}"


def calcular_icms(
    valor_produto: float,
    aliquota_percentual: float,
    reducao_percentual: float,
    desconto_percentual: float,
    sobrepor: bool = False,
    arredondar: bool = True,
) -> Dict[str, Dict[str, float]]:
    """
    Calcula ICMS com e sem redução de base.
    - valor_produto: valor total do produto
    - aliquota_percentual: alíquota do ICMS em %
    - reducao_percentual: redução da base de cálculo em %
    - desconto_percentual: desconto em %
    - sobrepor: quando True, a redução é aplicada sobre o valor original (sem desconto);
                quando False, a redução é aplicada após o desconto (encadeado).
    - arredondar: quando True, arredonda resultados para 2 casas decimais.
    Retorna um dicionário com campos 'sem_reducao' e 'com_reducao'.
    """
    valor = max(0.0, float(valor_produto))
    aliq = max(0.0, float(aliquota_percentual)) / 100.0
    red = max(0.0, float(reducao_percentual)) / 100.0
    desc = max(0.0, float(desconto_percentual)) / 100.0

    desconto_valor = valor * desc
    base_sem_reducao = valor - desconto_valor

    base_para_reducao = valor if sobrepor else base_sem_reducao
    base_reduzida = base_para_reducao * (1.0 - red)

    icms_sem_reducao = base_sem_reducao * aliq
    icms_com_reducao = base_reduzida * aliq
    valor_isento = base_para_reducao - base_reduzida

    resultado = {
        "sem_reducao": {
            "base_calculo": base_sem_reducao,
            "icms": icms_sem_reducao,
        },
        "com_reducao": {
            "base_calculo_reduzida": base_reduzida,
            "icms": icms_com_reducao,
            "valor_isento": valor_isento,
        },
    }
    resultado["sem_reducao"], resultado["com_reducao"] = aplicar_se_necessario(
        arredondar, resultado["sem_reducao"], resultado["com_reducao"]
    )
    return resultado


def montar_texto_resultado(dados: Dict[str, Dict[str, float]], reducao_percentual: float) -> str:
    """
    Monta o texto do resultado conforme o formato solicitado.
    Regras:
    - Se reducao_percentual &gt; 0: exibe somente o bloco com redução
    - Se reducao_percentual == 0: exibe somente o bloco sem redução
    """
    sem = dados["sem_reducao"]
    com = dados["com_reducao"]

    if reducao_percentual and reducao_percentual > 0:
        linhas = [
            f"Base de Cálculo Reduzida: {_br_currency(com['base_calculo_reduzida'])}",
            f"ICMS: {_br_currency(com['icms'])}",
            f"Valor Isento: {_br_currency(com['valor_isento'])}",
        ]
    else:
        linhas = [
            f"Base de Cálculo: {_br_currency(sem['base_calculo'])}",
            f"ICMS: {_br_currency(sem['icms'])}",
        ]
    return "\n".join(linhas)


# Assinatura (meio do arquivo): Allan da costa araujo
# Data de criação: 16/01/2026
# Assinatura (final do arquivo): Allan da costa araujo
