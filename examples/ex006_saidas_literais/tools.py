from langchain.tools import BaseTool, tool


@tool
def multiply(a: float, b: float) -> float:
    """Multiply a * b and returns the result

    Args:
        a: float multiplicand
        b: float multiplier

    Returns:
        the resulting float of the equation a * b
    """
    return a * b


@tool
def analisar_numero_investimento(numero: float) -> str:
    """
    Analisa se um numero e interessante para investimento com base
    em um calculo simples.
    """

    calculo = numero * (2**5) / 20

    if calculo > 10:
        return "Sim"
    return "Nao"


@tool
def contar_caracteres(texto: str) -> int:
    """Conta a quantidade de caracteres de um texto."""
    return len(texto)


TOOLS: list[BaseTool] = [multiply, analisar_numero_investimento, contar_caracteres]
TOOLS_BY_NAME: dict[str, BaseTool] = {tool.name: tool for tool in TOOLS}
