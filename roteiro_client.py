import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    # Configura parâmetros para conexão com o servidor
    server_params = StdioServerParameters(
        command="python",
        args=["roteiro_server.py"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # Obtém o roteiro completo
            response_roteiro = await session.call_tool("roteiro")
            print("Roteiro completo:", response_roteiro)
            
            # Obtém detalhes de uma cena específica
            response_cena = await session.call_tool("cena", {"numero": "2"})
            print("Detalhes da cena:", response_cena)

if __name__ == "__main__":
    asyncio.run(main())