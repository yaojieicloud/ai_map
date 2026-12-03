# DocumentInsightAgentContextMcpService Property

| DocumentInsightAgentContextMcpService Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the MCP (Model Context Protocol) service.[GetMcpEndpoints](M_Spotfire_Dxp_Framework_Ai_Mcp_McpService_GetMcpEndpoints.md)returns the

            MCP servers (endpoints) configured for the current session; call[GetTools](M_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint_GetTools.md)on the ones you want to obtain their tools to pass into a

            chat completion call.Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public McpService McpService { get; }
```

##### Property Value
Type:[McpService](T_Spotfire_Dxp_Framework_Ai_Mcp_McpService.md)
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[DocumentInsightAgentContext Class](T_Spotfire_Dxp_Application_Insights_DocumentInsightAgentContext.md)[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)