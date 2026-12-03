# ColorRuleGetService Method

| ColorRuleGetService Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to provide services accessible

            from this node and its descendants.

            If you can not provide the requested service, you should callbase.GetServicewhich relays the request to the owner 

            or to theAnalysisApplicationif no owner is set.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColorRule Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorRule.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)[Spotfire.Dxp.ApplicationAnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)