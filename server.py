"""
MCP Server para Flet 0.28.3
Proporciona documentación actualizada sobre controles y uso de Flet 0.28.3
"""
import json
import os
from pathlib import Path
from typing import Any, Sequence
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Resource, Tool, TextContent

# Inicializar servidor
server = Server("flet-0.28.3")

# Directorio base del servidor
BASE_DIR = Path(__file__).parent
DOCS_DIR = BASE_DIR / "docs"


def load_doc(filename: str) -> dict:
    """Cargar documento JSON"""
    filepath = DOCS_DIR / filename
    if filepath.exists():
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def search_in_docs(query: str, docs: dict) -> list[dict]:
    """Buscar en documentos"""
    results = []
    query_lower = query.lower()
    
    for key, value in docs.items():
        if isinstance(value, dict):
            # Buscar en nombre y descripción
            name = value.get('name', '').lower()
            description = value.get('description', '').lower()
            code = value.get('code', '').lower()
            
            if query_lower in name or query_lower in description or query_lower in code:
                results.append({
                    'key': key,
                    'name': value.get('name', key),
                    'description': value.get('description', ''),
                    'code': value.get('code', ''),
                    'notes': value.get('notes', '')
                })
    
    return results


@server.list_resources()
async def list_resources() -> list[Resource]:
    """Listar recursos disponibles"""
    return [
        Resource(
            uri="flet://controls/standard",
            name="Controles Estándar de Flet 0.28.3",
            description="Documentación de controles estándar de Flet 0.28.3",
            mimeType="application/json"
        ),
        Resource(
            uri="flet://controls/custom",
            name="Controles Propios",
            description="Documentación de controles propios como TreeView",
            mimeType="application/json"
        ),
        Resource(
            uri="flet://dialogs",
            name="Diálogos en Flet 0.28.3",
            description="Guía completa de diálogos (AlertDialog) en Flet 0.28.3",
            mimeType="application/json"
        ),
        Resource(
            uri="flet://icons",
            name="Iconos y Colores",
            description="Guía de iconos y colores en Flet 0.28.3",
            mimeType="application/json"
        ),
        Resource(
            uri="flet://examples",
            name="Ejemplos de Código",
            description="Ejemplos prácticos de uso de Flet 0.28.3",
            mimeType="application/json"
        ),
    ]


@server.read_resource()
async def read_resource(uri: str) -> str:
    """Leer recurso"""
    if uri == "flet://controls/standard":
        doc = load_doc("controls_standard.json")
        return json.dumps(doc, indent=2, ensure_ascii=False)
    
    elif uri == "flet://controls/custom":
        doc = load_doc("controls_custom.json")
        return json.dumps(doc, indent=2, ensure_ascii=False)
    
    elif uri == "flet://dialogs":
        doc = load_doc("dialogs.json")
        return json.dumps(doc, indent=2, ensure_ascii=False)
    
    elif uri == "flet://icons":
        doc = load_doc("icons_colors.json")
        return json.dumps(doc, indent=2, ensure_ascii=False)
    
    elif uri == "flet://examples":
        doc = load_doc("examples.json")
        return json.dumps(doc, indent=2, ensure_ascii=False)
    
    else:
        raise ValueError(f"Recurso desconocido: {uri}")


@server.list_tools()
async def list_tools() -> list[Tool]:
    """Listar herramientas disponibles"""
    return [
        Tool(
            name="search_flet_docs",
            description="Buscar en la documentación de Flet 0.28.3",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Término de búsqueda"
                    },
                    "category": {
                        "type": "string",
                        "enum": ["controls", "dialogs", "icons", "examples", "all"],
                        "description": "Categoría a buscar",
                        "default": "all"
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="get_control_example",
            description="Obtener ejemplo de uso de un control específico",
            inputSchema={
                "type": "object",
                "properties": {
                    "control_name": {
                        "type": "string",
                        "description": "Nombre del control (ej: AlertDialog, TreeView, Icon)"
                    }
                },
                "required": ["control_name"]
            }
        ),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> Sequence[TextContent]:
    """Ejecutar herramienta"""
    if name == "search_flet_docs":
        query = arguments.get("query", "")
        category = arguments.get("category", "all")
        
        results = []
        
        if category in ["controls", "all"]:
            standard_docs = load_doc("controls_standard.json")
            custom_docs = load_doc("controls_custom.json")
            results.extend(search_in_docs(query, standard_docs))
            results.extend(search_in_docs(query, custom_docs))
        
        if category in ["dialogs", "all"]:
            dialog_docs = load_doc("dialogs.json")
            results.extend(search_in_docs(query, dialog_docs))
        
        if category in ["icons", "all"]:
            icon_docs = load_doc("icons_colors.json")
            results.extend(search_in_docs(query, icon_docs))
        
        if category in ["examples", "all"]:
            example_docs = load_doc("examples.json")
            results.extend(search_in_docs(query, example_docs))
        
        if results:
            output = f"Resultados de búsqueda para '{query}':\n\n"
            for i, result in enumerate(results[:10], 1):  # Limitar a 10 resultados
                output += f"{i}. {result['name']}\n"
                output += f"   {result['description']}\n"
                if result.get('code'):
                    output += f"   Código:\n{result['code']}\n"
                if result.get('notes'):
                    output += f"   Notas: {result['notes']}\n"
                output += "\n"
        else:
            output = f"No se encontraron resultados para '{query}'"
        
        return [TextContent(type="text", text=output)]
    
    elif name == "get_control_example":
        control_name = arguments.get("control_name", "").lower()
        
        # Buscar en controles estándar
        standard_docs = load_doc("controls_standard.json")
        custom_docs = load_doc("controls_custom.json")
        
        found = None
        
        # Buscar en estándar
        for key, value in standard_docs.items():
            if control_name in key.lower() or control_name in value.get('name', '').lower():
                found = value
                break
        
        # Buscar en custom si no se encontró
        if not found:
            for key, value in custom_docs.items():
                if control_name in key.lower() or control_name in value.get('name', '').lower():
                    found = value
                    break
        
        if found:
            output = f"Control: {found.get('name', control_name)}\n\n"
            output += f"Descripción: {found.get('description', '')}\n\n"
            if found.get('code'):
                output += f"Ejemplo de código:\n{found['code']}\n\n"
            if found.get('notes'):
                output += f"Notas importantes:\n{found['notes']}\n\n"
            if found.get('version_specific'):
                output += f"Específico para Flet 0.28.3:\n{found['version_specific']}\n"
        else:
            output = f"No se encontró información sobre el control '{control_name}'"
        
        return [TextContent(type="text", text=output)]
    
    else:
        raise ValueError(f"Herramienta desconocida: {name}")


async def main():
    """Función principal"""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

