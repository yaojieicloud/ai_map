# AddInInsightAgentRegistrarRegisterT Method (CustomDocumentInsightAgentFactoryT)

| AddInInsightAgentRegistrarRegisterT Method (CustomDocumentInsightAgentFactoryT) | Spotfire 15.1 API Reference |
| --- | --- |
Registers a document insight agent. It analyzes the analysis as a whole, so it can be

            invoked whether or not a visualization is selected.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Register<T>( CustomDocumentInsightAgentFactory<T> factory ) where T : CustomDocumentInsightAgent
```

##### Parameters
factoryType:[Spotfire.Dxp.Application.ExtensionCustomDocumentInsightAgentFactory](T_Spotfire_Dxp_Application_Extension_CustomDocumentInsightAgentFactory_1.md)TThe custom document insight agent factory to register.
##### Type Parameters
T
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[AddInInsightAgentRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_InsightAgentRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)