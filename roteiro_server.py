from mcp import (
    Server,
    Session,
    ToolDefinition,
    ToolCall,
    ToolRegistry,
    ServerParameters,
)

async def handle_roteiro(session: Session, call: ToolCall):
    # Simula um roteiro simples
    roteiro = {
        "cena1": "Personagem A entra em cena",
        "cena2": "Diálogo entre A e B",
        "cena3": "Clímax da história"
    }
    return roteiro

async def handle_cena(session: Session, call: ToolCall):
    # Recebe o número da cena e retorna detalhes
    numero_cena = call.parameters.get("numero", "1")
    cenas = {
        "1": "Detalhes da cena 1...",
        "2": "Detalhes da cena 2...",
        "3": "Detalhes da cena 3..."
    }
    return cenas.get(numero_cena, "Cena não encontrada")

async def main():
    # Registra as ferramentas disponíveis
    registry = ToolRegistry()
    registry.register(ToolDefinition("roteiro", handle_roteiro))
    registry.register(ToolDefinition("cena", handle_cena))

    # Configura e inicia o servidor
    server = Server(registry)
    params = ServerParameters()
    await server.serve(params)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())