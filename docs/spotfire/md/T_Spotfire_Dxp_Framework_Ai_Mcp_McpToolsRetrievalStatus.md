# McpToolsRetrievalStatus Enumeration

| McpToolsRetrievalStatus Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
How a[GetTools](M_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint_GetTools.md)call ended.Namespace:[Spotfire.Dxp.Framework.Ai.Mcp](N_Spotfire_Dxp_Framework_Ai_Mcp.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public enum McpToolsRetrievalStatus
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Success | 0 | The MCP server listed its tools, of which there may be none. |
|   | AuthorizationRequired | 1 | The user has to sign in to the MCP server before its tools become available. |
|   | Failed | 2 | The tools could not be retrieved: the MCP server was unreachable, timed out, or answered with something the client could not use. |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Ai.Mcp Namespace](N_Spotfire_Dxp_Framework_Ai_Mcp.md)