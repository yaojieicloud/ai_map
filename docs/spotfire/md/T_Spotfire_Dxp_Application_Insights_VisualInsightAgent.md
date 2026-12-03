# VisualInsightAgent Class

| VisualInsightAgent Class | Spotfire 15.1 API Reference |
| --- | --- |
Defines the contract for a custom insight agent that analyzes a visualization.

            Implementations run in a background thread with asynchronous progress and operate

            on a document snapshot provided by the[VisualInsightAgentContext](T_Spotfire_Dxp_Application_Insights_VisualInsightAgentContext.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.InsightsInsightAgent](T_Spotfire_Dxp_Application_Insights_InsightAgent.md)Spotfire.Dxp.Application.InsightsVisualInsightAgent[Spotfire.Dxp.Application.ExtensionCustomVisualInsightAgent](T_Spotfire_Dxp_Application_Extension_CustomVisualInsightAgent.md)Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class VisualInsightAgent : InsightAgent
```

The VisualInsightAgent type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [ExecuteCore](M_Spotfire_Dxp_Application_Insights_VisualInsightAgent_ExecuteCore.md) | Override this method to execute the insight agent. The implementation finds insights using a snapshot of the document and presents them to the user as a collection of agent insights. It is not allowed to make changes to the document since it only has access to a snapshot of the document. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Custom implementations should inherit from[CustomVisualInsightAgent](T_Spotfire_Dxp_Application_Extension_CustomVisualInsightAgent.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)