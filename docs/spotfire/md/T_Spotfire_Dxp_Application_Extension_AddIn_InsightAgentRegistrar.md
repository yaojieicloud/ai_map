# AddInInsightAgentRegistrar Class

| AddInInsightAgentRegistrar Class | Spotfire 15.1 API Reference |
| --- | --- |
This class is used when overriding the[RegisterInsightAgents(AddInInsightAgentRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterInsightAgents.md)method to register new insight agents.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInInsightAgentRegistrarNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public class InsightAgentRegistrar
```

The AddInInsightAgentRegistrar type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [RegisterT(CustomDocumentInsightAgentFactoryT)](M_Spotfire_Dxp_Application_Extension_AddIn_InsightAgentRegistrar_Register__1.md) | Registers a document insight agent. It analyzes the analysis as a whole, so it can be invoked whether or not a visualization is selected. |
|   | [RegisterT(CustomMarkingInsightAgentFactoryT)](M_Spotfire_Dxp_Application_Extension_AddIn_InsightAgentRegistrar_Register__1_1.md) | Registers a marking insight agent. It will be invoked when a user triggers Insights from Marking on a visualization. |
|   | [RegisterT(CustomVisualInsightAgentFactoryT)](M_Spotfire_Dxp_Application_Extension_AddIn_InsightAgentRegistrar_Register__1_2.md) | Registers a visual insight agent. It will be invoked when a user triggers Insights from a visualization. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)