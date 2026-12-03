# McpToolsRetrievalResult Class

| McpToolsRetrievalResult Class | Spotfire 15.1 API Reference |
| --- | --- |
The result of a[GetTools](M_Spotfire_Dxp_Framework_Ai_Mcp_McpEndpoint_GetTools.md)call.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.Ai.McpMcpToolsRetrievalResultNamespace:[Spotfire.Dxp.Framework.Ai.Mcp](N_Spotfire_Dxp_Framework_Ai_Mcp.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class McpToolsRetrievalResult
```

The McpToolsRetrievalResult type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Status](P_Spotfire_Dxp_Framework_Ai_Mcp_McpToolsRetrievalResult_Status.md) | Gets how the retrieval ended. |
|   | [Tools](P_Spotfire_Dxp_Framework_Ai_Mcp_McpToolsRetrievalResult_Tools.md) | Gets the retrieved tools as AiTool instances to pass into a chat completion call. Empty unless Status is Success. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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