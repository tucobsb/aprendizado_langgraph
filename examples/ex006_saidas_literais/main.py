from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langgraph.graph.state import RunnableConfig
from rich import print
from rich.prompt import Prompt

from .graph import build_graph
from .prompts import SYSTEM_PROMPT


def main() -> None:
    graph = build_graph()

    # # Para pegar codigo dos grafos
    # mermaid_code = graph.get_graph().draw_mermaid()
    # print(mermaid_code)

    config = RunnableConfig(configurable={"thread_id": 1})
    all_messages: list[BaseMessage] = []

    prompt = Prompt()
    Prompt.prompt_suffix = ""

    while True:
        user_input = prompt.ask("[bold cyan]Voce: \n")
        print("\n---\n")

        if user_input.lower() in ["q", "quit"]:
            break

        human_message = HumanMessage(user_input)
        current_loop_messages = [human_message]

        if len(all_messages) == 0:
            current_loop_messages = [SystemMessage(SYSTEM_PROMPT), human_message]
        else:
            current_loop_messages = all_messages + [human_message]

        result = graph.invoke({"messages": current_loop_messages}, config=config)
        analise = result["analise"]  
                
        print("[bold cyan]RESPOSTA ESTRUTURADA:\n")
        print(analise.model_dump_json(indent=2))
        
        if analise.politica:
            print(f"[bold cyan]CARACTERES DO RESUMO:[/] {result['quantidade_caracteres_resumo']}")
        else:
            print(f"[bold cyan]RESUMO EM 2 PALAVRAS:[/] {result['resumo_duas_palavras']}")

        print("\n---\n")

        all_messages = result["messages"]

    print(all_messages)


if __name__ == "__main__":
    main()
