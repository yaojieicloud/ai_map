# McpEndpointGetTools Method

| McpEndpointGetTools Method | Spotfire 15.1 API Reference |
| --- | --- |
Retrieves the MCP server's tools as[AiTool](T_Spotfire_Dxp_Framework_Ai_AiTool.md)instances to pass into a chat completion call.

            The first call contacts the MCP server and blocks until it answers; later calls return the same result.Namespace:[Spotfire.Dxp.Framework.Ai.Mcp](N_Spotfire_Dxp_Framework_Ai_Mcp.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public McpToolsRetrievalResult GetTools()
```

##### Return Value
Type:[McpToolsRetrievalResult](T_Spotfire_Dxp_Framework_Ai_Mcp_McpToolsRetrievalResult.md)The retrieved tools and the status of the retrieval.
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[McpEndpoint Class](T_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint.md)[Spotfire.Dxp.Framework.Ai.Mcp Namespace](N_Spotfire_Dxp_Framework_Ai_Mcp.md)