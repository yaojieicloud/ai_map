# McpService Class

| McpService Class | Spotfire 15.1 API Reference |
| --- | --- |
The MCP (Model Context Protocol) entry point. Call[GetMcpEndpoints](M_Spotfire_Dxp_Framework_Ai_Mcp_McpService_GetMcpEndpoints.md)to list the MCP endpoints

            configured for the current session, then call[GetTools](M_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint_GetTools.md)on the ones whose tools

            you want as[AiTool](T_Spotfire_Dxp_Framework_Ai_AiTool.md)instances to pass into a chat completion call.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.Ai.McpMcpServiceNamespace:[Spotfire.Dxp.Framework.Ai.Mcp](N_Spotfire_Dxp_Framework_Ai_Mcp.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class McpService
```

The McpService type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetMcpEndpoints](M_Spotfire_Dxp_Framework_Ai_Mcp_McpService_GetMcpEndpoints.md) | Lists the MCP endpoints configured for the current session, which can be filtered before calling GetTools on the ones whose tools are wanted. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Ai.Mcp Namespace](N_Spotfire_Dxp_Framework_Ai_Mcp.md)