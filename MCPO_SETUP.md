# MCPO Setup Guide for Be Higashi Free LLM

## What is MCPO?

MCPO (MCP to OpenAPI proxy) is a proxy server that converts Model Context Protocol (MCP) tools into OpenAPI-compatible HTTP endpoints. This allows your Be Higashi Free LLM instance to use MCP tools through standard REST APIs.

### Why Use MCPO?

- **Security**: MCP servers typically use stdio, which is insecure. MCPO adds proper authentication and security.
- **Compatibility**: Converts MCP tools to OpenAPI format that Open WebUI can consume
- **Auto-documentation**: Generates interactive API docs for each tool automatically
- **Hot-reload**: Configuration changes are applied without restarting services

## Available MCP Tools

The default configuration includes:

1. **time** - Time-related operations (current time, timezone conversions)
   - Endpoint: `http://localhost:8001/time`
   - Docs: `http://localhost:8001/time/docs`

2. **memory** - Persistent memory/context storage
   - Endpoint: `http://localhost:8001/memory`
   - Docs: `http://localhost:8001/memory/docs`

3. **connpass** - Japanese tech event search (connpass API)
   - Endpoint: `http://localhost:8001/connpass`
   - Docs: `http://localhost:8001/connpass/docs`

## Configuration

### MCPO Configuration File

Edit `mcpo-config.json` to add or modify MCP servers:

```json
{
  "mcpServers": {
    "your-tool-name": {
      "command": "uvx",
      "args": ["mcp-server-package-name"],
      "env": {
        "ENV_VAR": "value"
      }
    }
  }
}
```

### Environment Variables

In `.env` file:

- `MCPO_API_KEY`: Authentication key for MCPO endpoints (change from default!)
- `MCPO_PORT`: Port for MCPO service (default: 8001)

## Integration with Open WebUI

### Step 1: Start Services

```bash
docker-compose up -d
```

### Step 2: Verify MCPO is Running

```bash
# Check service status
docker-compose ps mcpo

# View MCPO logs
docker-compose logs mcpo

# Test API endpoint
curl http://localhost:8001/docs
```

### Step 3: Add MCP Tools to Open WebUI

1. Open Be Higashi Free LLM at `http://localhost:3000`
2. Navigate to **Admin Panel** → **Tools**
3. Click **Add Tool Server**
4. Configure each tool:
   - **Name**: `time` (or `memory`, `connpass`)
   - **Type**: `MCP (Streamable HTTP)`
   - **URL**: `http://mcpo-higashi:8000/time` (internal Docker network)
   - **Authentication**: `Bearer Token`
   - **API Key**: Your `MCPO_API_KEY` value
5. Click **Save**
6. Repeat for each MCP tool you want to use

### Step 4: Enable Tools in Chat

1. Start a new chat
2. Click the **Tools** icon
3. Enable the MCP tools you want to use
4. The AI can now use these tools in responses!

## Adding New MCP Servers

### Finding MCP Servers

Browse available MCP servers:
- Official MCP servers: https://github.com/modelcontextprotocol
- Community servers: https://github.com/topics/mcp-server

### Example: Adding a New Server

1. Edit `mcpo-config.json`:

```json
{
  "mcpServers": {
    "existing-tools": "...",
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/allowed/path"]
    }
  }
}
```

2. Save the file (MCPO will auto-reload with `--hot-reload` enabled)

3. Add the new tool in Open WebUI Admin Panel

## Troubleshooting

### MCPO Container Won't Start

```bash
# Check logs
docker-compose logs mcpo

# Common issues:
# - Invalid JSON in mcpo-config.json
# - Missing MCP server packages
# - Port conflicts
```

### MCP Tool Not Working

1. Check MCPO logs: `docker-compose logs mcpo`
2. Test the tool endpoint directly:
   ```bash
   curl -H "Authorization: Bearer YOUR_API_KEY" \
        http://localhost:8001/TOOL_NAME/docs
   ```
3. Verify the tool is listed in MCPO root: `http://localhost:8001/`

### Authentication Errors

- Ensure `MCPO_API_KEY` in `.env` matches the key configured in Open WebUI
- Check that you're using `Bearer Token` authentication type
- Verify the API key doesn't have extra spaces or quotes

### Tool Not Appearing in Chat

1. Verify tool is enabled in Admin Panel → Tools
2. Check that the tool server is marked as "Active"
3. Restart Open WebUI container: `docker-compose restart open-webui`

## Security Recommendations

> [!WARNING]
> Change the default `MCPO_API_KEY` in production!

1. Generate a strong API key:
   ```bash
   openssl rand -base64 32
   ```

2. Update `.env`:
   ```bash
   MCPO_API_KEY=your-generated-key-here
   ```

3. Restart services:
   ```bash
   docker-compose restart mcpo
   ```

4. Update the API key in Open WebUI Admin Panel for each tool

## Advanced Configuration

### Using SSE MCP Servers

For Server-Sent Events (SSE) based MCP servers:

```json
{
  "mcpServers": {
    "sse-tool": {
      "type": "sse",
      "url": "http://your-sse-server:8080/sse",
      "headers": {
        "Authorization": "Bearer token"
      }
    }
  }
}
```

### Using Streamable HTTP MCP Servers

```json
{
  "mcpServers": {
    "http-tool": {
      "type": "streamable-http",
      "url": "http://your-http-server:8080/mcp"
    }
  }
}
```

### Disabling Specific Tools

```json
{
  "mcpServers": {
    "time": {
      "command": "uvx",
      "args": ["mcp-server-time"],
      "disabledTools": ["convert_time", "get_timezone"]
    }
  }
}
```

## Resources

- MCPO GitHub: https://github.com/open-webui/mcpo
- MCP Documentation: https://modelcontextprotocol.io/
- Open WebUI Docs: https://docs.openwebui.com/
- MCP Server Registry: https://github.com/topics/mcp-server
