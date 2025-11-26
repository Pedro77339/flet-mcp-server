#!/usr/bin/env node
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  ListResourcesRequestSchema,
  ReadResourceRequestSchema,
  ListToolsRequestSchema,
  CallToolRequestSchema,
} from '@modelcontextprotocol/sdk/types.js';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Cargar documentación
const docsDir = path.join(__dirname, 'docs');

function loadDoc(filename) {
  try {
    const filePath = path.join(docsDir, filename);
    const data = fs.readFileSync(filePath, 'utf8');
    return JSON.parse(data);
  } catch (error) {
    console.error(`Error loading ${filename}:`, error);
    return {};
  }
}

// Crear servidor
const server = new Server(
  {
    name: 'flet-docs',
    version: '1.0.0',
  },
  {
    capabilities: {
      resources: {},
      tools: {},
    },
  }
);

// Listar recursos
server.setRequestHandler(ListResourcesRequestSchema, async () => {
  return {
    resources: [
      {
        uri: 'flet://treeview',
        name: 'TreeView Documentation',
        description: 'Complete TreeView documentation for Flet 0.28.3',
        mimeType: 'application/json',
      },
      {
        uri: 'flet://controls/custom',
        name: 'Custom Controls',
        description: 'All custom controls available in Flet 0.28.3',
        mimeType: 'application/json',
      },
    ],
  };
});

// Leer recursos
server.setRequestHandler(ReadResourceRequestSchema, async (request) => {
  const uri = request.params.uri;
  
  if (uri === 'flet://treeview') {
    const docs = loadDoc('controls_custom.json');
    const treeview = docs.TreeView || {};
    return {
      contents: [
        {
          uri: uri,
          mimeType: 'application/json',
          text: JSON.stringify(treeview, null, 2),
        },
      ],
    };
  }
  
  if (uri === 'flet://controls/custom') {
    const docs = loadDoc('controls_custom.json');
    return {
      contents: [
        {
          uri: uri,
          mimeType: 'application/json',
          text: JSON.stringify(docs, null, 2),
        },
      ],
    };
  }
  
  throw new Error(`Unknown resource: ${uri}`);
});

// Listar herramientas
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: 'get_treeview_info',
        description: 'Get complete information about TreeView control in Flet 0.28.3',
        inputSchema: {
          type: 'object',
          properties: {},
        },
      },
      {
        name: 'search_flet_docs',
        description: 'Search in Flet 0.28.3 documentation',
        inputSchema: {
          type: 'object',
          properties: {
            query: {
              type: 'string',
              description: 'Search query',
            },
          },
          required: ['query'],
        },
      },
    ],
  };
});

// Ejecutar herramientas
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;
  
  if (name === 'get_treeview_info') {
    const docs = loadDoc('controls_custom.json');
    const treeview = docs.TreeView || {};
    
    let result = `TreeView - ${treeview.description || ''}\n\n`;
    result += `Example Code:\n${treeview.code || ''}\n\n`;
    result += `Available Methods:\n`;
    
    if (treeview.methods) {
      for (const [method, desc] of Object.entries(treeview.methods)) {
        result += `- ${method}: ${desc}\n`;
      }
    }
    
    return {
      content: [
        {
          type: 'text',
          text: result,
        },
      ],
    };
  }
  
  if (name === 'search_flet_docs') {
    const query = args.query?.toLowerCase() || '';
    const docs = loadDoc('controls_custom.json');
    const results = [];
    
    for (const [key, value] of Object.entries(docs)) {
      const nameMatch = key.toLowerCase().includes(query);
      const descMatch = (value.description || '').toLowerCase().includes(query);
      
      if (nameMatch || descMatch) {
        results.push(`${key}: ${value.description || ''}`);
      }
    }
    
    const resultText = results.length > 0
      ? results.join('\n')
      : 'No results found';
    
    return {
      content: [
        {
          type: 'text',
          text: resultText,
        },
      ],
    };
  }
  
  throw new Error(`Unknown tool: ${name}`);
});

// Iniciar servidor
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error('Flet MCP Server running on stdio');
}

main().catch((error) => {
  console.error('Server error:', error);
  process.exit(1);
});
