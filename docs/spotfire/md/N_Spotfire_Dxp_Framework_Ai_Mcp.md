# Spotfire.Dxp.Framework.Ai.Mcp Namespace

| Spotfire.Dxp.Framework.Ai.Mcp Namespace | Spotfire 15.1 API Reference |
| --- | --- |

## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [McpEndpoint](T_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint.md) | An endpoint for a single MCP (Model Context Protocol) server configured for the current session, returned by GetMcpEndpoints. It exposes the MCP server's identifying metadata and a GetTools method that returns its tools as AiTool instances to pass into a chat completion call. |
|   | [McpService](T_Spotfire_Dxp_Framework_Ai_Mcp_McpService.md) | The MCP (Model Context Protocol) entry point. Call GetMcpEndpoints to list the MCP endpoints configured for the current session, then call GetTools on the ones whose tools you want as AiTool instances to pass into a chat completion call. |
|   | [McpToolsRetrievalResult](T_Spotfire_Dxp_Framework_Ai_Mcp_McpToolsRetrievalResult.md) | The result of a GetTools call. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [McpToolsRetrievalStatus](T_Spotfire_Dxp_Framework_Ai_Mcp_McpToolsRetrievalStatus.md) | How a GetTools call ended. |
