#!/usr/bin/env python3
"""
MCP Server para Flet 0.28.3 - Version Simplificada
"""
import json
import sys
import logging
from pathlib import Path
from typing import Any

# Configurar logging para stderr
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger('flet-mcp')

try:
    from mcp.server import Server
    from mcp.server.stdio import stdio_server
    from mcp.types import Resource, Tool, TextContent
    logger.info("MCP imports successful")
except ImportError as e:
    logger.error(f"Failed to import MCP: {e}")
    sys.exit(1)

# Directorio base
BASE_DIR = Path(__file__).parent
DOCS_DIR = BASE_DIR / "docs"
logger.info(f"Base dir: {BASE_DIR}, Docs dir: {DOCS_DIR}")

# Crear servidor
server = Server("flet-docs")
logger.info("Server instance created")


def load_doc(filename: str) -> dict:
    """Cargar documento JSON"""
    try:
        filepath = DOCS_DIR / filename
        logger.info(f"Loading doc: {filepath}")
        if filepath.exists():
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                logger.info(f"Loaded {filename} successfully")
                return data
        logger.warning(f"File not found: {filepath}")
        return {}
    except Exception as e:
        logger.error(f"Error loading {filename}: {e}")
        return {}


@server.list_resources()
async def list_resources() -> list[Resource]:
    """Listar recursos disponibles"""
    logger.info("list_resources called")
    return [
        Resource(
            uri="flet://treeview",
            name="TreeView en Flet 0.28.3",
            description="Documentacion completa de TreeView",
            mimeType="application/json"
        ),
        Resource(
            uri="flet://controls",
            name="Controles Custom",
            description="Todos los controles custom disponibles",
            mimeType="application/json"
        ),
    ]


@server.read_resource()
async def read_resource(uri: str) -> str:
    """Leer recurso"""
    logger.info(f"read_resource called: {uri}")
    
    if uri == "flet://treeview":
        docs = load_doc("controls_custom.json")
        if "TreeView" in docs:
            return json.dumps(docs["TreeView"], indent=2, ensure_ascii=False)
        return json.dumps({"error": "TreeView not found"}, indent=2)
    
    elif uri == "flet://controls":
        docs = load_doc("controls_custom.json")
        return json.dumps(docs, indent=2, ensure_ascii=False)
    
    return json.dumps({"error": "Unknown resource"}, indent=2)


@server.list_tools()
async def list_tools() -> list[Tool]:
    """Listar herramientas"""
    logger.info("list_tools called")
    return [
        Tool(
            name="get_treeview_info",
            description="Obtener informacion sobre TreeView en Flet 0.28.3",
            inputSchema={
                "type": "object",
                "properties": {},
            }
        ),
        Tool(
            name="search_flet_docs",
            description="Buscar en documentacion de Flet 0.28.3",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Termino de busqueda"
                    }
                },
                "required": ["query"]
            }
        ),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """Ejecutar herramienta"""
    logger.info(f"call_tool: {name} with args: {arguments}")
    
    if name == "get_treeview_info":
        docs = load_doc("controls_custom.json")
        if "TreeView" in docs:
            info = docs["TreeView"]
            result = f"TreeView - {info['description']}\n\n"
            result += f"Codigo de ejemplo:\n{info['code']}\n\n"
            result += f"Metodos disponibles:\n"
            for method, desc in info['methods'].items():
                result += f"- {method}: {desc}\n"
            return [TextContent(type="text", text=result)]
        return [TextContent(type="text", text="TreeView no encontrado")]
    
    elif name == "search_flet_docs":
        query = arguments.get("query", "").lower()
        docs = load_doc("controls_custom.json")
        results = []
        
        for key, value in docs.items():
            name_match = query in key.lower()
            desc_match = query in value.get("description", "").lower()
            if name_match or desc_match:
                results.append(f"{key}: {value.get('description', '')}")
        
        if results:
            return [TextContent(type="text", text="\n".join(results))]
        return [TextContent(type="text", text="No se encontraron resultados")]
    
    return [TextContent(type="text", text=f"Herramienta desconocida: {name}")]


async def main():
    """Funcion principal"""
    logger.info("Starting MCP server...")
    try:
        async with stdio_server() as (read_stream, write_stream):
            logger.info("Server streams established")
            await server.run(
                read_stream,
                write_stream,
                server.create_initialization_options()
            )
    except Exception as e:
        logger.error(f"Server error: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    import asyncio
    logger.info("=== Flet MCP Server Starting ===")
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)
