# VisualInsightAgentExecuteCore Method

| VisualInsightAgentExecuteCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to execute the insight agent. The implementation finds insights using a snapshot of the

            document and presents them to the user as a collection of agent insights. It is not allowed to make changes

            to the document since it only has access to a snapshot of the document.Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected abstract void ExecuteCore( VisualInsightAgentContext context )
```

##### Parameters
contextType:[Spotfire.Dxp.Application.InsightsVisualInsightAgentContext](T_Spotfire_Dxp_Application_Insights_VisualInsightAgentContext.md)The execution context providing access to the document snapshot, visualization, and AI services.
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[VisualInsightAgent Class](T_Spotfire_Dxp_Application_Insights_VisualInsightAgent.md)[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)