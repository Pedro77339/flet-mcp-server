# Instalación del MCP Server para Flet 0.28.3

## Requisitos Previos

- Python 3.8 o superior
- pip

## Instalación

1. **Instalar dependencias:**

```bash
cd mcp_flet_0.28.3
pip install -r requirements.txt
```

2. **Configurar MCP en tu cliente:**

### Para Cursor/Claude Desktop

Edita el archivo de configuración MCP (típicamente en `~/.config/mcp.json` o similar):

```json
{
  "mcpServers": {
    "flet-0.28.3": {
      "command": "python",
      "args": ["-m", "mcp_flet_0.28.3.server"],
      "cwd": "/ruta/completa/a/tu/proyecto/mcp_flet_0.28.3",
      "env": {
        "PYTHONPATH": "/ruta/completa/a/tu/proyecto"
      }
    }
  }
}
```

**Nota:** Reemplaza `/ruta/completa/a/tu/proyecto` con la ruta absoluta a tu proyecto.

### Para Windows (Cursor)

El archivo de configuración puede estar en:
- `%APPDATA%\Cursor\User\globalStorage\saoudrizwan.claude-dev\settings\cline_mcp_settings.json`
- O en la configuración de Cursor directamente

Ejemplo para Windows:

```json
{
  "mcpServers": {
    "flet-0.28.3": {
      "command": "python",
      "args": ["-m", "mcp_flet_0.28.3.server"],
      "cwd": "C:\\python\\remotev2\\mcp_flet_0.28.3",
      "env": {
        "PYTHONPATH": "C:\\python\\remotev2"
      }
    }
  }
}
```

## Verificación

Para verificar que el servidor funciona:

```bash
python -m mcp_flet_0.28.3.server
```

Si no hay errores, el servidor está funcionando correctamente.

## Uso

Una vez configurado, el servidor MCP estará disponible para cualquier LLM compatible con MCP. Puedes:

1. **Consultar recursos:**
   - `flet://controls/standard` - Controles estándar
   - `flet://controls/custom` - Controles propios
   - `flet://dialogs` - Guía de diálogos
   - `flet://icons` - Iconos y colores
   - `flet://examples` - Ejemplos

2. **Usar herramientas:**
   - `search_flet_docs` - Buscar en la documentación
   - `get_control_example` - Obtener ejemplo de un control

## Actualización de Documentación

Para actualizar la documentación, edita los archivos JSON en `docs/`:

- `controls_standard.json` - Controles estándar de Flet
- `controls_custom.json` - Controles propios (TreeView, etc.)
- `dialogs.json` - Información sobre diálogos
- `icons_colors.json` - Iconos y colores
- `examples.json` - Ejemplos de código

## Solución de Problemas

### Error: "No module named 'mcp'"

```bash
pip install mcp
```

### Error: "Module not found"

Asegúrate de que `PYTHONPATH` incluya el directorio raíz del proyecto.

### El servidor no responde

Verifica que la ruta en `cwd` sea correcta y que el módulo pueda importarse.

