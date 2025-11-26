# Configuraciones MCP por Cliente

## 🎯 Claude Desktop

**Ubicación:** `%APPDATA%\Claude\claude_desktop_config.json`  
**Ruta completa:** `C:\Users\pcama\AppData\Roaming\Claude\claude_desktop_config.json`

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

**Después de configurar:** Reinicia Claude Desktop completamente.

---

## 💻 Cursor

**Ubicación:** `~/.cursor/mcp.json` o configuración del workspace

```json
{
  "mcpServers": {
    "flet-docs": {
      "command": "node",
      "args": ["C:\\python\\mcp\\mcp_flet_0.28.3\\index.js"]
    }
  }
}
```

**Después de configurar:** Recarga la ventana (Ctrl+Shift+P → "Reload Window")

---

## 🌊 Windsurf

**Ubicación:** `~/.codeium/windsurf/mcp_config.json`

```json
{
  "mcpServers": {
    "flet-docs": {
      "command": "node",
      "args": ["C:\\python\\mcp\\mcp_flet_0.28.3\\index.js"]
    }
  }
}
```

**Después de configurar:** Reinicia Windsurf

---

## ⚡ Zed

**Ubicación:** Configuración de Zed (Settings → Extensions → MCP)

```json
{
  "mcp": {
    "servers": {
      "flet-docs": {
        "command": "node",
        "args": ["C:\\python\\mcp\\mcp_flet_0.28.3\\index.js"]
      }
    }
  }
}
```

**Después de configurar:** Recarga Zed

---

## 🔧 VS Code (con extensión MCP)

**Ubicación:** `.vscode/mcp.json` en el workspace

```json
{
  "mcpServers": {
    "flet-docs": {
      "command": "node",
      "args": ["C:\\python\\mcp\\mcp_flet_0.28.3\\index.js"]
    }
  }
}
```

**Después de configurar:** Recarga ventana

---

## 🐧 Para Linux/Mac

Cambiar las rutas a formato Unix:

```json
{
  "mcpServers": {
    "flet-docs": {
      "command": "node",
      "args": ["/ruta/absoluta/al/servidor/index.js"]
    }
  }
}
```

---

## ✅ Verificar Instalación

### 1. Verificar Node.js
```bash
node --version
# Debe mostrar v16+ o superior
```

### 2. Verificar dependencias del MCP
```bash
cd C:\python\mcp\mcp_flet_0.28.3
npm install
```

### 3. Probar servidor manualmente
```bash
node C:\python\mcp\mcp_flet_0.28.3\index.js
# Debe mostrar: "Flet MCP Server running on stdio"
# Presiona Ctrl+C para salir
```

---

## 🔍 Verificar en el Cliente

Una vez configurado, pregunta al LLM:

```
"Busca 'AlertDialog' en la documentación de Flet"
```

Si responde con información específica de Flet 0.28.3, ¡el MCP está funcionando!

---

## 📝 Notas Importantes

1. **Rutas absolutas:** Siempre usa rutas absolutas, no relativas
2. **Backslashes en Windows:** Usa `\\` en JSON (escapados)
3. **Node.js requerido:** El servidor necesita Node.js instalado
4. **Reinicio necesario:** Siempre reinicia el cliente después de configurar
5. **Un servidor, múltiples clientes:** Puedes usar el mismo servidor en todos tus editores

---

## 🐛 Solución de Problemas

### "Cannot find module '@modelcontextprotocol/sdk'"
```bash
cd C:\python\mcp\mcp_flet_0.28.3
npm install
```

### "Server transport closed"
- Verifica que Node.js esté en el PATH
- Usa ruta absoluta a node.exe en Windows
- Revisa los logs del cliente MCP

### "Tool not found"
- Reinicia el cliente completamente
- Verifica que la configuración JSON sea válida
- Comprueba que el servidor inicie manualmente

---

**Última actualización:** 2025-11-26
