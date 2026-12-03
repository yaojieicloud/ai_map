# McpEndpoint Class

| McpEndpoint Class | Spotfire 15.1 API Reference |
| --- | --- |
An endpoint for a single MCP (Model Context Protocol) server configured for the current session, returned

            by[GetMcpEndpoints](M_Spotfire_Dxp_Framework_Ai_Mcp_McpService_GetMcpEndpoints.md). It exposes the MCP server's identifying metadata and a[GetTools](M_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint_GetTools.md)method that returns its tools as[AiTool](T_Spotfire_Dxp_Framework_Ai_AiTool.md)instances to pass into a

            chat completion call.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.Ai.McpMcpEndpointNamespace:[Spotfire.Dxp.Framework.Ai.Mcp](N_Spotfire_Dxp_Framework_Ai_Mcp.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class McpEndpoint
```

The McpEndpoint type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint_Description.md) | Gets the optional human-readable description of the MCP endpoint, or null when it has none. |
|   | [Id](P_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint_Id.md) | Gets the identifier the Spotfire Server assigned to this endpoint, or Empty when it has none. |
|   | [Name](P_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint_Name.md) | Gets the human-readable display name of the MCP endpoint. |
|   | [ServerUrl](P_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint_ServerUrl.md) | Gets the URL of the MCP endpoint, or null when it is not known. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetTools](M_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint_GetTools.md) | Retrieves the MCP server's tools as AiTool instances to pass into a chat completion call. The first call contacts the MCP server and blocks until it answers; later calls return the same result. |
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