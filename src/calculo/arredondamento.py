# Assinatura: Allan da costa araujo
# Módulo de arredondamento: funções auxiliares para arredondar valores
# e aplicar arredondamento condicional conforme a flag da UI.
# Assinatura: Allan da costa araujo

from typing import Dict


def arredonda(valor: float, casas: int = 2) -> float:
    """
    Arredonda um valor numérico para o número de casas decimais desejado.
    """
    return round(float(valor), casas)


def arredonda_dict(dados: Dict[str, float], casas: int = 2) -> Dict[str, float]:
    """
    Arredonda todos os valores de um dicionário numérico.
    """
    return {k: arredonda(v, casas) for k, v in dados.items()}


def aplicar_se_necessario(flag: bool, sem: Dict[str, float], com: Dict[str, float]) -> (Dict[str, float], Dict[str, float]):
    """
    Se flag for True, arredonda os dicionários 'sem' e 'com' para 2 casas.
    Caso contrário, retorna os originais.
    """
    if flag:
        return arredonda_dict(sem), arredonda_dict(com)
    return sem, com


# Assinatura (meio do arquivo): Allan da costa araujo
# Data de criação: 16/01/2026
# Assinatura (final do arquivo): Allan da costa araujo

