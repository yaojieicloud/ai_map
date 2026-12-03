# ColorRuleGetService Method

| ColorRuleGetService Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to provide services accessible

            from this node and its descendants.

            If you can not provide the requested service, you should callbase.GetServicewhich relays the request to the owner 

            or to theAnalysisApplicationif no owner is set.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColorRule Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorRule.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)[Spotfire.Dxp.ApplicationAnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)