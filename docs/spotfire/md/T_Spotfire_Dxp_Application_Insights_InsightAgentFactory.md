# InsightAgentFactory Class

| InsightAgentFactory Class | Spotfire 15.1 API Reference |
| --- | --- |
Abstract base factory class for insight agents.Do not use this class directly, instead use[CustomMarkingInsightAgentFactoryT](T_Spotfire_Dxp_Application_Extension_CustomMarkingInsightAgentFactory_1.md),[CustomVisualInsightAgentFactoryT](T_Spotfire_Dxp_Application_Extension_CustomVisualInsightAgentFactory_1.md)or[CustomDocumentInsightAgentFactoryT](T_Spotfire_Dxp_Application_Extension_CustomDocumentInsightAgentFactory_1.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.InsightsInsightAgentFactory[Spotfire.Dxp.Application.InsightsDocumentInsightAgentFactory](T_Spotfire_Dxp_Application_Insights_DocumentInsightAgentFactory.md)[Spotfire.Dxp.Application.InsightsMarkingInsightAgentFactory](T_Spotfire_Dxp_Application_Insights_MarkingInsightAgentFactory.md)[Spotfire.Dxp.Application.InsightsVisualInsightAgentFactory](T_Spotfire_Dxp_Application_Insights_VisualInsightAgentFactory.md)Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class InsightAgentFactory
```

The InsightAgentFactory type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateImpl](M_Spotfire_Dxp_Application_Insights_InsightAgentFactory_CreateImpl.md) | Creates the insight agent instance. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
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