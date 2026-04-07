# https://docs.langchain.com/oss/python/integrations/tools/playwright

import asyncio

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_community.agent_toolkits import PlayWrightBrowserToolkit
from playwright.async_api import async_playwright

from rich import print

# Tools disponíveis no PlayWrightBrowserToolkit:
# - navigate_browser  : navega para uma URL
# - previous_page     : volta para a página anterior
# - click_element     : clica em um elemento por seletor CSS
# - extract_text      : extrai texto da página atual (usa BeautifulSoup)
# - extract_hyperlinks: extrai links da página atual (usa BeautifulSoup)
# - get_elements      : seleciona elementos por seletor CSS com atributos
# - current_webpage   : retorna a URL da página atual


## Posso usar as ferramentas do playwright sem depender de locators: 
async def uso_direto():
    """Demonstra uso direto das ferramentas sem agente."""

    # Inicialização manual do playwright (evita run_until_complete dentro de loop já ativo)
    playwright = await async_playwright().start()
    async_browser = await playwright.chromium.launch(headless=True)
    toolkit = PlayWrightBrowserToolkit.from_browser(async_browser=async_browser)
    tools = toolkit.get_tools()

    tools_by_name = {tool.name: tool for tool in tools}
    extract_text_tool = tools_by_name["extract_text"]
    extract_hyperlinks_tool = tools_by_name["extract_hyperlinks"]
    current_page_tool = tools_by_name["current_webpage"]

    # Navegar diretamente pelo playwright — navigate_tool usa waitUntil="load" com 30s fixo,
    # o que causa timeout em páginas pesadas como o G1.
    # domcontentloaded é suficiente para extrair texto/links e é muito mais rápido.
    page = await async_browser.new_page()
    await page.goto("https://g1.globo.com/", wait_until="domcontentloaded", timeout=60000)
    print("Navegação concluída")

    # URL atual
    url = await current_page_tool.arun({})
    print("Página atual:", url)

    # Extrair todo o texto da página
    texto = await extract_text_tool.arun({})
    print("\n--- TEXTO ---")
    print(texto[:3000])  # primeiros 3000 chars para não sobrecarregar o terminal

    # Extrair links da página
    links = await extract_hyperlinks_tool.arun({"absolute_urls": True})
    print("\n--- LINKS ---")
    print(links[:2000])

    await async_browser.close()
    await playwright.stop()


## Posso delegar para o agente a escolha e uso dessas ferramentas: 
async def uso_com_agente():
    """Demonstra uso das ferramentas dentro de um agente ReAct."""

    playwright = await async_playwright().start()
    async_browser = await playwright.chromium.launch(headless=True)

    # Pré-navegar com domcontentloaded para evitar timeout do navigate_browser tool
    page = await async_browser.new_page()
    page.set_default_navigation_timeout(60000)  # navigate_browser usa o timeout padrão da página
    await page.goto("https://g1.globo.com/", wait_until="domcontentloaded", timeout=60000)
   
    toolkit = PlayWrightBrowserToolkit.from_browser(async_browser=async_browser)
    tools = toolkit.get_tools()

    model = init_chat_model(
        # model="Qwen/Qwen2.5-14B-Instruct-AWQ",
        # model_provider="openai",
        # base_url="http://localhost:8010/v1",
        # api_key="local",
        # temperature=0.3,

        model="gpt-4o-mini",
        model_provider="openai",
        temperature=0,     
    )
    

    # create_agent é compatível com StructuredTools (múltiplos args)
    agent = create_agent(model=model, tools=tools)

    # A página já está carregada — o agente só precisa extrair o conteúdo
    # Em ambas as mensagens, o agente não é capaz de identificar a notícia principal. Mas, aparentemente, ele sabe usar as ferramentas corretas disponíveis. 
    result = await agent.ainvoke(
        {"messages": [("user",
            "Use extract_hyperlinks para listar os links da página atual. "
            "Escolha o link da principal notícia (um link de artigo do g1.globo.com). "
            "Use navigate_browser para acessar esse link. "
            "Use extract_text para extrair o conteúdo completo da notícia e me mostre o texto."
        )]}        
        # {"messages": [("user",
        #     "Acesse o link da notícia principal da página atual e me dê o seu conteúdo."
        # )]}        
    )

    # A última mensagem contém a resposta final do agente
    print(result["messages"][-1].content)

    await async_browser.close()
    await playwright.stop()


if __name__ == "__main__":
    # asyncio.run(uso_direto())
    asyncio.run(uso_com_agente())
