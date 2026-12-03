# McpServiceGetMcpEndpoints Method

| McpServiceGetMcpEndpoints Method | Spotfire 15.1 API Reference |
| --- | --- |
Lists the MCP endpoints configured for the current session, which can be filtered before calling[GetTools](M_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint_GetTools.md)on the ones whose tools are wanted.Namespace:[Spotfire.Dxp.Framework.Ai.Mcp](N_Spotfire_Dxp_Framework_Ai_Mcp.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IEnumerable<McpEndpoint> GetMcpEndpoints()
```

##### Return Value
Type:IEnumerable[McpEndpoint](T_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint.md)The MCP endpoints, or an empty sequence when none are available.
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[McpService Class](T_Spotfire_Dxp_Framework_Ai_Mcp_McpService.md)[Spotfire.Dxp.Framework.Ai.Mcp Namespace](N_Spotfire_Dxp_Framework_Ai_Mcp.md)