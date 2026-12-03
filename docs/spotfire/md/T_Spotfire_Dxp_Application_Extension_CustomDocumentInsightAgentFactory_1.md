# CustomDocumentInsightAgentFactoryT Class

| CustomDocumentInsightAgentFactoryT Class | Spotfire 15.1 API Reference |
| --- | --- |
Custom factory class for creating custom document insight agents.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.InsightsInsightAgentFactory](T_Spotfire_Dxp_Application_Insights_InsightAgentFactory.md)[Spotfire.Dxp.Application.InsightsDocumentInsightAgentFactory](T_Spotfire_Dxp_Application_Insights_DocumentInsightAgentFactory.md)Spotfire.Dxp.Application.ExtensionCustomDocumentInsightAgentFactoryTNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class CustomDocumentInsightAgentFactory<T> : DocumentInsightAgentFactory where T : CustomDocumentInsightAgent
```

##### Type Parameters
TThe type of the custom document insight agent.
The CustomDocumentInsightAgentFactoryT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomDocumentInsightAgentFactoryT](M_Spotfire_Dxp_Application_Extension_CustomDocumentInsightAgentFactory_1__ctor.md) | Initializes a new instance of the CustomDocumentInsightAgentFactoryT class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AgentRequiresAi](P_Spotfire_Dxp_Application_Extension_CustomDocumentInsightAgentFactory_1_AgentRequiresAi.md) | Gets a value indicating whether this agent requires an AI service to function. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateCore](M_Spotfire_Dxp_Application_Extension_CustomDocumentInsightAgentFactory_1_CreateCore.md) | Creates the document insight agent instance. |
|   | [CreateImpl](M_Spotfire_Dxp_Application_Insights_DocumentInsightAgentFactory_CreateImpl.md) | Creates the insight agent instance.(Inherited from[DocumentInsightAgentFactory](T_Spotfire_Dxp_Application_Insights_DocumentInsightAgentFactory.md).) |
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
Supported in: 15.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)