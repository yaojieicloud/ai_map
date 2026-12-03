# MarkingInsightAgentContextReportResult Method

| MarkingInsightAgentContextReportResult Method | Spotfire 15.1 API Reference |
| --- | --- |
Reports the result found by the agent, including any insights (if any where found).Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ReportResult( string title, string summary, IEnumerable<AgentInsight> insights = null )
```

##### Parameters
titleType:SystemStringThe title of the result.summaryType:SystemStringA summary of the result.insights(Optional)Type:System.Collections.GenericIEnumerable[AgentInsight](T_Spotfire_Dxp_Application_Insights_AgentInsight.md)Any agent insights found by the agent that the user can act on.
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[MarkingInsightAgentContext Class](T_Spotfire_Dxp_Application_Insights_MarkingInsightAgentContext.md)[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)