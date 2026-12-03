# ReferenceStatisticLayerGetService Method

| ReferenceStatisticLayerGetService Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to provide services accessible

            from this node and its descendants.

            If you can not provide the requested service, you should callbase.GetServicewhich relays the request to the owner 

            or to theAnalysisApplicationif no owner is set.Namespace:[Spotfire.Dxp.Application.Visuals.ReferenceElements](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8
## See Also

---

##### Reference
[ReferenceStatisticLayer Class](T_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceStatisticLayer.md)[Spotfire.Dxp.Application.Visuals.ReferenceElements Namespace](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)[Spotfire.Dxp.ApplicationAnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)