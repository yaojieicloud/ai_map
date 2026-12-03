# AddInOnAnalysisServicesRegistered Method

| AddInOnAnalysisServicesRegistered Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to lookup and access analysis services during the per-analysis startup 

            phase of the application.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual void OnAnalysisServicesRegistered( AddInServiceProvider serviceProvider )
```

##### Parameters
serviceProviderType:[Spotfire.Dxp.Application.ExtensionAddInServiceProvider](T_Spotfire_Dxp_Application_Extension_AddIn_ServiceProvider.md)An object that provides access to analysis services.
## Remarks

---
For TIBCO Spotfire Web Player, the distinction between global, user and analysis services

            is important.  There is one analysis service instance per active analysis.
This method is called after all analysis services for a given analysis instance have been registered with the application.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)