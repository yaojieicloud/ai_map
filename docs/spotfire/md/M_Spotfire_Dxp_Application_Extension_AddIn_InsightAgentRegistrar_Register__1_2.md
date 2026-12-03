# AddInInsightAgentRegistrarRegisterT Method (CustomVisualInsightAgentFactoryT)

| AddInInsightAgentRegistrarRegisterT Method (CustomVisualInsightAgentFactoryT) | Spotfire 15.1 API Reference |
| --- | --- |
Registers a visual insight agent. It will be invoked when a user triggers

            Insights from a visualization.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Register<T>( CustomVisualInsightAgentFactory<T> factory ) where T : CustomVisualInsightAgent
```

##### Parameters
factoryType:[Spotfire.Dxp.Application.ExtensionCustomVisualInsightAgentFactory](T_Spotfire_Dxp_Application_Extension_CustomVisualInsightAgentFactory_1.md)TThe custom visual insight agent factory to register.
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