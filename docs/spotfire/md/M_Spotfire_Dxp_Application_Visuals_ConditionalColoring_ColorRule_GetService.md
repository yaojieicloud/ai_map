# ColorRuleGetService Method

| ColorRuleGetService Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to provide services accessible

            from this node and its descendants.

            If you can not provide the requested service, you should callbase.GetServicewhich relays the request to the owner 

            or to theAnalysisApplicationif no owner is set.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected override Object GetService( Type serviceType )
```

##### Parameters
serviceTypeType:SystemTypeThe type of the service to obtain.
##### Return Value
Type:ObjectThe service of typeserviceTypeornullif no such service is available.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColorRule Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorRule.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)[Spotfire.Dxp.ApplicationAnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)