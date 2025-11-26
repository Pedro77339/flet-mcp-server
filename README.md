# 📚 Flet 0.28.3 MCP Server

Servidor MCP (Model Context Protocol) que proporciona documentación precisa y actualizada de Flet 0.28.3 para LLMs.

---

## 🎯 ¿Qué es esto?

Un servidor MCP local que permite a **cualquier LLM compatible** (Claude, Cursor, Windsurf, etc.) acceder a documentación precisa de Flet 0.28.3, evitando errores comunes de versiones incorrectas.

### Problema que resuelve:
- ❌ LLMs usan sintaxis incorrecta de versiones antiguas de Flet
- ❌ `ft.icons.HOME` no existe en 0.28.3
- ❌ `ft.colors.BLUE` no existe en 0.28.3
- ❌ `dialog.open = True` no funciona en 0.28.3

### Solución:
- ✅ Documentación específica de Flet 0.28.3
- ✅ Sintaxis correcta con strings: `"home"`, `"#2196F3"`
- ✅ Métodos correctos: `page.open(dialog)`

---

## 🚀 Instalación Rápida

### 1. Clonar o descargar este repositorio
```bash
cd C:\python\mcp\mcp_flet_0.28.3
```

### 2. Instalar dependencias
```bash
npm install
```

### 3. Configurar tu cliente MCP

**Claude Desktop:**
```json
{
  "mcpServers": {
    "flet-docs": {
      "command": "C:\\Program Files\\nodejs\\node.exe",
      "args": ["C:\\python\\mcp\\mcp_flet_0.28.3\\index.js"]
    }
  }
}
```

Ver [CONFIGURACION_CLIENTES.md](CONFIGURACION_CLIENTES.md) para otros clientes.

### 4. Reiniciar el cliente

---

## 🛠️ Herramientas Disponibles

### `get_treeview_info`
Obtiene información completa del control TreeView personalizado.

**Uso:**
```
"Dame información sobre TreeView"
```

### `search_flet_docs(query)`
Busca en la documentación de Flet 0.28.3.

**Uso:**
```
"Busca 'AlertDialog' en Flet"
"¿Qué controles hay para iconos?"
```

---

## 📖 Controles Documentados


### Controles Estándar (17)
- AlertDialog, SnackBar, Icon, IconButton
- TextField, ElevatedButton, TextButton
- Container, Column, Row, ListTile
- Text, Image, Card, Tabs, Divider, AppBar

### Controles Personalizados (3)
- TreeView (árbol jerárquico)
- TreeViewItem (items del árbol)
- IconConfig (configuración de iconos)

---

## ⚠️ Reglas Críticas de Flet 0.28.3

### ✅ Sintaxis Correcta

```python
# Iconos como strings
ft.Icon("home", color="#2196F3")
ft.IconButton(icon="settings")

# Colores como hex strings
ft.Container(bgcolor="#4CAF50")
ft.Text("Hola", color="#FF0000")

# Diálogos con page.open()
dialog = ft.AlertDialog(
    title=ft.Text("Título"),
    content=ft.Text("Contenido")
)
page.open(dialog)  # ✅ Correcto

# SnackBar con overlay
snackbar = ft.SnackBar(content=ft.Text("Mensaje"))
page.overlay.append(snackbar)
snackbar.open = True
page.update()
```

### ❌ Sintaxis Incorrecta (NO FUNCIONA)

```python
# NO usar ft.icons
ft.Icon(ft.icons.HOME)  # ❌ No existe en 0.28.3

# NO usar ft.colors
ft.Container(bgcolor=ft.colors.GREEN)  # ❌ No existe

# NO usar dialog.open
dialog.open = True  # ❌ No funciona
page.dialog = dialog  # ❌ No funciona
```

---

## 📁 Estructura del Proyecto

```
mcp_flet_0.28.3/
├── index.js                      # Servidor MCP principal
├── package.json                  # Dependencias Node.js
├── README.md                     # Este archivo
├── GUIA_PARA_LLMS.md            # Guía completa para LLMs
├── PROMPT_COPIAR_PEGAR.txt      # Prompt listo para copiar
├── CONFIGURACION_CLIENTES.md    # Configs por cliente
└── docs/                         # Documentación JSON
    ├── controls_standard.json    # Controles estándar
    ├── controls_custom.json      # TreeView y custom
    ├── examples.json             # Ejemplos de código
    └── icons_colors.json         # Referencias
```

---

## 🎯 Uso con Diferentes LLMs

### Claude Desktop (Ya configurado)
```
"Busca 'TextField' en la documentación de Flet"
```

### Cursor
1. Configurar en `~/.cursor/mcp.json`
2. Recargar ventana
3. Usar en el chat de Cursor

### Windsurf
1. Configurar en `~/.codeium/windsurf/mcp_config.json`
2. Reiniciar Windsurf
3. Usar en Cascade

Ver [CONFIGURACION_CLIENTES.md](CONFIGURACION_CLIENTES.md) para más detalles.

---

## 📋 Prompt para Otro LLM

Copia el contenido de [PROMPT_COPIAR_PEGAR.txt](PROMPT_COPIAR_PEGAR.txt) y pégalo al inicio de tu conversación con cualquier LLM que tenga el MCP configurado.

**Contenido del prompt:**
```
Tengo un servidor MCP llamado "flet-docs" que proporciona
documentación de Flet 0.28.3. SIEMPRE usa las herramientas
del MCP para consultas sobre Flet...
```

---

## 🔍 Verificar Funcionamiento

### Prueba 1: TreeView
```
"Dame información sobre TreeView"
```
Debe retornar documentación completa con código de ejemplo.

### Prueba 2: Búsqueda
```
"Busca 'icon' en la documentación"
```
Debe encontrar Icon, IconButton, IconConfig.

### Prueba 3: AlertDialog
```
"¿Cómo uso AlertDialog en Flet 0.28.3?"
```
Debe responder con `page.open(dialog)`, NO `dialog.open = True`.

---

## 🐛 Solución de Problemas

### El servidor no inicia
```bash
# Verificar Node.js
node --version

# Reinstalar dependencias
cd C:\python\mcp\mcp_flet_0.28.3
npm install
```

### "Tool not found" en el LLM
1. Verifica la configuración JSON
2. Reinicia el cliente completamente
3. Revisa los logs del cliente

### Respuestas incorrectas
Verifica que el LLM esté usando las herramientas del MCP.
Pega el prompt de [PROMPT_COPIAR_PEGAR.txt](PROMPT_COPIAR_PEGAR.txt).

---

## 📊 Estadísticas

- **Herramientas:** 2
- **Recursos:** 2  
- **Controles documentados:** 20+
- **Ejemplos de código:** 20+
- **Tamaño:** ~50KB de documentación JSON

---

## 🚀 Próximas Mejoras

- [ ] Agregar más controles de Flet
- [ ] Ejemplos interactivos con código ejecutable
- [ ] Documentación de eventos y callbacks
- [ ] Herramienta para validar código Flet
- [ ] Soporte para otras versiones de Flet

---

## 📝 Licencia

MIT License - Uso libre para proyectos personales y comerciales.

---

## 👥 Contribuir

¿Encontraste un error en la documentación?  
¿Quieres agregar más controles?

1. Edita los archivos JSON en `docs/`
2. Prueba con `node index.js`
3. Comparte tus cambios

---

## 📞 Soporte

**Archivos de ayuda:**
- [GUIA_PARA_LLMS.md](GUIA_PARA_LLMS.md) - Guía completa
- [CONFIGURACION_CLIENTES.md](CONFIGURACION_CLIENTES.md) - Configs
- [PROMPT_COPIAR_PEGAR.txt](PROMPT_COPIAR_PEGAR.txt) - Prompt listo

---

**Creado:** Noviembre 2025  
**Versión:** 1.0.0  
**Flet:** 0.28.3
