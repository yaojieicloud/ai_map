# AddInRegisterInsightModules Method

| AddInRegisterInsightModules Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to register InsightModules with the application.

            For each new type of InsightModule, it is registered with the[AddInInsightModuleRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_InsightModuleRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual void RegisterInsightModules( IServiceProvider serviceProvider, AddInInsightModuleRegistrar registrar )
```

##### Parameters
serviceProviderType:SystemIServiceProviderObject responsible for providing services.registrarType:[Spotfire.Dxp.Application.ExtensionAddInInsightModuleRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_InsightModuleRegistrar.md)Object responsible for registering new InsightModules.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)