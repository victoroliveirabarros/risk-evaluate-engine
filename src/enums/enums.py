from enum import Enum


class CargoTypeEnum(str, Enum):
    PERIGOSA = "Produtos Químicos Perigosos"
    PERECIVEL = "Alimentos Perecíveis"
    ELETRONICO = "Eletrônicos Sensíveis"
    OUTROS = "Outros"


class WeatherConditionEnum(str, Enum):
    CHUVA_FORTE = "Chuva Forte com Ventos"
    NEVE_GELO = "Neve/Gelo"
    ENSOLARADO = "Ensolarado"
    NUBLADO = "Nublado"
    OUTROS = "Outros"
