# AddInRegisterInsightAgents Method

| AddInRegisterInsightAgents Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to register insight agents with the application.

            Use the registrar to register[MarkingInsightAgent](T_Spotfire_Dxp_Application_Insights_MarkingInsightAgent.md)and[VisualInsightAgent](T_Spotfire_Dxp_Application_Insights_VisualInsightAgent.md)implementations.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void RegisterInsightAgents( AddInInsightAgentRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInInsightAgentRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_InsightAgentRegistrar.md)Object responsible for registering new insight agents.
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)