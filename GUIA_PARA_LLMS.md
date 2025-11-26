# 🎯 Guía para LLMs: Usar el MCP de Flet 0.28.3

## 📋 Información del Servidor MCP

**Nombre:** flet-docs  
**Ubicación:** C:\python\mcp\mcp_flet_0.28.3\  
**Tipo:** Servidor MCP local (Node.js)  
**Propósito:** Proporcionar documentación precisa de Flet 0.28.3

---

## 🔧 Configuración del Cliente MCP

### Para Claude Desktop
Agregar a `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "flet-docs": {
      "command": "C:\\Program Files\\nodejs\\node.exe",
      "args": [
        "C:\\python\\mcp\\mcp_flet_0.28.3\\index.js"
      ]
    }
  }
}
```

### Para Cursor / Windsurf / VS Code
Agregar a la configuración MCP del editor:
```json
{
  "mcpServers": {
    "flet-docs": {
      "command": "node",
      "args": [
        "C:\\python\\mcp\\mcp_flet_0.28.3\\index.js"
      ]
    }
  }
}
```

---

## 🛠️ Herramientas Disponibles

El servidor proporciona **2 herramientas**:

### 1. `get_treeview_info`
**Descripción:** Obtener información completa sobre el control TreeView  
**Parámetros:** Ninguno  
**Retorna:** Documentación completa de TreeView con código de ejemplo

**Ejemplo de uso:**
```
"Dame información sobre TreeView en Flet 0.28.3"
```

### 2. `search_flet_docs`
**Descripción:** Buscar en la documentación de Flet 0.28.3  
**Parámetros:**
- `query` (string, requerido): Término de búsqueda

**Ejemplo de uso:**
```
"Busca 'icon' en la documentación de Flet"
"¿Qué controles hay relacionados con botones?"
```

---

## 📚 Controles Documentados

### Controles Estándar
- AlertDialog
- SnackBar
- Icon
- IconButton
- TextField
- ElevatedButton
- TextButton
- Container
- Column
- Row
- ListTile
- Text
- Image
- Card
- Tabs
- Divider
- AppBar

### Controles Personalizados
- TreeView
- TreeViewItem
- IconConfig

---

## ⚠️ Reglas Críticas de Flet 0.28.3

### ✅ Correcto:
```python
# Iconos como strings
ft.Icon("home", color="#2196F3")

# Colores como hex strings
ft.Container(bgcolor="#4CAF50")

# Diálogos con page.open()
dialog = ft.AlertDialog(...)
page.open(dialog)  # ✅ CORRECTO
```

### ❌ Incorrecto:
```python
# NO usar ft.icons
ft.Icon(ft.icons.HOME)  # ❌ NO EXISTE en 0.28.3

# NO usar ft.colors
ft.Container(bgcolor=ft.colors.GREEN)  # ❌ NO EXISTE

# NO usar dialog.open
dialog.open = True  # ❌ NO FUNCIONA
page.dialog = dialog  # ❌ NO FUNCIONA
```

---

## 🎯 Casos de Uso Típicos

### Caso 1: Consultar control específico
```
Usuario: "¿Cómo uso AlertDialog en Flet 0.28.3?"
LLM: [Llama a search_flet_docs con query="AlertDialog"]
```

### Caso 2: Buscar por funcionalidad
```
Usuario: "¿Qué controles hay para mostrar íconos?"
LLM: [Llama a search_flet_docs con query="icon"]
```

### Caso 3: TreeView específico
```
Usuario: "Dame info del TreeView"
LLM: [Llama a get_treeview_info]
```

---

## 📖 Recursos Adicionales

- **Documentación JSON:** C:\python\mcp\mcp_flet_0.28.3\docs\
  - controls_standard.json - Controles estándar de Flet
  - controls_custom.json - TreeView y controles personalizados
  - examples.json - Ejemplos de código
  - icons_colors.json - Referencia de iconos y colores

---

## 🚀 Ejemplo de Prompt para el LLM

```
Tengo acceso a un MCP llamado "flet-docs" que proporciona documentación
de Flet 0.28.3. 

Reglas importantes:
1. En Flet 0.28.3 NO existe ft.icons.*, usar strings: "home", "settings"
2. NO existe ft.colors.*, usar hex: "#2196F3", "#4CAF50"  
3. AlertDialog se abre con page.open(dialog), NO con dialog.open = True
4. SnackBar debe agregarse a page.overlay antes de snackbar.open = True

Herramientas disponibles:
- get_treeview_info: Info completa de TreeView
- search_flet_docs(query): Buscar en documentación

Cuando te pregunte sobre Flet, SIEMPRE usa estas herramientas primero
para obtener información precisa de la versión 0.28.3.
```

---

## ✅ Verificación de Funcionamiento

Para verificar que el MCP está funcionando, pide al LLM:

```
"Busca 'AlertDialog' en la documentación de Flet"
```

Debería responder con información específica de cómo usar AlertDialog
en Flet 0.28.3, incluyendo el método correcto page.open(dialog).

---

## 🔍 Solución de Problemas

### Problema: "Tool not found"
**Solución:** Verificar que el servidor MCP esté configurado correctamente
y que el cliente haya sido reiniciado.

### Problema: "Cannot find module"
**Solución:** Verificar que Node.js esté instalado y que las dependencias
estén instaladas con `npm install` en el directorio del MCP.

### Problema: "No results found"
**Solución:** Intentar con términos de búsqueda diferentes o más generales.

---

## 📊 Estadísticas del MCP

- **Controles documentados:** 20+
- **Ejemplos de código:** 20+
- **Herramientas:** 2
- **Recursos:** 2
- **Tamaño total:** ~50KB de documentación

---

**Fecha de creación:** Noviembre 2025  
**Versión de Flet:** 0.28.3  
**Última actualización:** 2025-11-26
