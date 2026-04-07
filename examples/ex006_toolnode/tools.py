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
    Analisa se um número é interessante para investimento com base
    em um cálculo simples.
    """

    calculo = numero * (2**5) / 20

    if calculo > 10:
        return "Sim"
    else:
        return "Não"


TOOLS: list[BaseTool] = [multiply, analisar_numero_investimento]
TOOLS_BY_NAME: dict[str, BaseTool] = {tool.name: tool for tool in TOOLS}