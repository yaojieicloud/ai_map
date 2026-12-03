# DocumentInsightAgentContext Class

| DocumentInsightAgentContext Class | Spotfire 15.1 API Reference |
| --- | --- |
Provides the execution context for a[DocumentInsightAgent](T_Spotfire_Dxp_Application_Insights_DocumentInsightAgent.md).

            The context is created inside a snapshot read callback, so all document node

            properties are snapshot nodes that can be accessed directly without additional

            snapshot reads.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.InsightsDocumentInsightAgentContextNamespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class DocumentInsightAgentContext
```

The DocumentInsightAgentContext type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AiService](P_Spotfire_Dxp_Application_Insights_DocumentInsightAgentContext_AiService.md) | Gets the AI service. |
|   | [Document](P_Spotfire_Dxp_Application_Insights_DocumentInsightAgentContext_Document.md) | Gets the snapshot document. |
|   | [ImportContext](P_Spotfire_Dxp_Application_Insights_DocumentInsightAgentContext_ImportContext.md) | Gets the import context. |
|   | [McpService](P_Spotfire_Dxp_Application_Insights_DocumentInsightAgentContext_McpService.md) | Gets the MCP (Model Context Protocol) service. GetMcpEndpoints returns the MCP servers (endpoints) configured for the current session; call GetTools on the ones you want to obtain their tools to pass into a chat completion call. |
|   | [UserInteraction](P_Spotfire_Dxp_Application_Insights_DocumentInsightAgentContext_UserInteraction.md) | Gets the user interaction capabilities. This can be used to report progress, display messages, or prompt the user during insight agent execution. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ReportResult](M_Spotfire_Dxp_Application_Insights_DocumentInsightAgentContext_ReportResult.md) | Reports the result found by the agent, including any insights (if any where found). |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)