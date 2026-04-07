from langchain_core.messages import AIMessage, HumanMessage

from .state import AnaliseTexto, State
from .tools import contar_caracteres
from .utils import load_llm

from .prompts import TWO_WORD_SUMMARY_PROMPT
from rich import print


def _debug_state(state: State) -> None:
    # print(state.get("messages"))
    print(state.get("analise"))
    print(state.get("quantidade_caracteres_resumo"))
    print(state.get("resumo_duas_palavras"))


def call_llm(state: State) -> State:
    print("> call llm")    
    _debug_state(state)    
    structured_llm = load_llm().with_structured_output(AnaliseTexto)
    result = structured_llm.invoke(state["messages"])
    return {
        "analise": result,
        "messages": [AIMessage(content=result.model_dump_json())],
    }


def count_resume_chars(state: State) -> State:
    print("> count resume chars")
    _debug_state(state)    
    quantidade_caracteres = contar_caracteres.invoke({"texto": state["analise"].resumo})
    return {"quantidade_caracteres_resumo": quantidade_caracteres}


def summarize_in_two_words(state: State) -> State:
    print("> summarize in two words")
    _debug_state(state)    
    llm = load_llm()
    resumo_duas_palavras = llm.invoke(
        [
            HumanMessage(
                content=f"{TWO_WORD_SUMMARY_PROMPT}\n\nTexto: {state['analise'].resumo}"
            )
        ]
    ).content.strip()
    return {
        "resumo_duas_palavras": resumo_duas_palavras,
        "messages": [AIMessage(content=resumo_duas_palavras)],
    }
