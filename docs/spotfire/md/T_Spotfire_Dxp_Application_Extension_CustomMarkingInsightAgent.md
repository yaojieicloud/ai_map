# CustomMarkingInsightAgent Class

| CustomMarkingInsightAgent Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for implementing custom[MarkingInsightAgent](T_Spotfire_Dxp_Application_Insights_MarkingInsightAgent.md)s.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.InsightsInsightAgent](T_Spotfire_Dxp_Application_Insights_InsightAgent.md)[Spotfire.Dxp.Application.InsightsMarkingInsightAgent](T_Spotfire_Dxp_Application_Insights_MarkingInsightAgent.md)Spotfire.Dxp.Application.ExtensionCustomMarkingInsightAgentNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class CustomMarkingInsightAgent : MarkingInsightAgent
```

The CustomMarkingInsightAgent type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomMarkingInsightAgent](M_Spotfire_Dxp_Application_Extension_CustomMarkingInsightAgent__ctor.md) | Initializes a new instance of the CustomMarkingInsightAgent class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [ExecuteCore](M_Spotfire_Dxp_Application_Insights_MarkingInsightAgent_ExecuteCore.md) | Override this method to execute the insight agent. The implementation finds insights using a snapshot of the document and presents them to the user as a collection of agent insights. It is not allowed to make changes to the document since it only has access to a snapshot of the document.(Inherited from[MarkingInsightAgent](T_Spotfire_Dxp_Application_Insights_MarkingInsightAgent.md).) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Register implementations via[RegisterInsightAgents(AddInInsightAgentRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterInsightAgents.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)