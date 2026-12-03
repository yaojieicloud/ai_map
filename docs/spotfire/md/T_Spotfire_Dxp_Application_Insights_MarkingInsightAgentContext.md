# MarkingInsightAgentContext Class

| MarkingInsightAgentContext Class | Spotfire 15.1 API Reference |
| --- | --- |
Provides the execution context for a[MarkingInsightAgent](T_Spotfire_Dxp_Application_Insights_MarkingInsightAgent.md).

            The context is created inside a snapshot read callback, so all document node

            properties are snapshot nodes that can be accessed directly without additional

            snapshot reads.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.InsightsMarkingInsightAgentContextNamespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class MarkingInsightAgentContext
```

The MarkingInsightAgentContext type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AiService](P_Spotfire_Dxp_Application_Insights_MarkingInsightAgentContext_AiService.md) | Gets the AI service. |
|   | [AnalyzedColumn](P_Spotfire_Dxp_Application_Insights_MarkingInsightAgentContext_AnalyzedColumn.md) | Gets the analyzed marking column snapshot node. |
|   | [Document](P_Spotfire_Dxp_Application_Insights_MarkingInsightAgentContext_Document.md) | Gets the snapshot document. |
|   | [ImportContext](P_Spotfire_Dxp_Application_Insights_MarkingInsightAgentContext_ImportContext.md) | Gets the import context. |
|   | [McpService](P_Spotfire_Dxp_Application_Insights_MarkingInsightAgentContext_McpService.md) | Gets the MCP (Model Context Protocol) service. GetMcpEndpoints returns the MCP endpoints configured for the current session; call GetTools on the ones whose tools you want to pass into a chat completion call. |
|   | [UserInteraction](P_Spotfire_Dxp_Application_Insights_MarkingInsightAgentContext_UserInteraction.md) | Gets the user interaction capabilities. This can be used to send messages, prompts, or other interactions back to the user during insight agent execution. |
|   | [Visual](P_Spotfire_Dxp_Application_Insights_MarkingInsightAgentContext_Visual.md) | Gets the originating visual snapshot node. This can be used to access visual metadata such as axis expressions, data table references, and marking configuration. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ReportResult](M_Spotfire_Dxp_Application_Insights_MarkingInsightAgentContext_ReportResult.md) | Reports the result found by the agent, including any insights (if any where found). |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)