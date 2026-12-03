# AddInInsightAgentRegistrarRegisterT Method (CustomMarkingInsightAgentFactoryT)

| AddInInsightAgentRegistrarRegisterT Method (CustomMarkingInsightAgentFactoryT) | Spotfire 15.1 API Reference |
| --- | --- |
Registers a marking insight agent. It will be invoked when a user triggers

            Insights from Marking on a visualization.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Register<T>( CustomMarkingInsightAgentFactory<T> factory ) where T : CustomMarkingInsightAgent
```

##### Parameters
factoryType:[Spotfire.Dxp.Application.ExtensionCustomMarkingInsightAgentFactory](T_Spotfire_Dxp_Application_Extension_CustomMarkingInsightAgentFactory_1.md)TThe custom marking insight agent factory to register.
##### Type Parameters
T
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[AddInInsightAgentRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_InsightAgentRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)