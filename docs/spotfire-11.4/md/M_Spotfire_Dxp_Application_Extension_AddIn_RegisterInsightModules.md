# AddInRegisterInsightModules Method

| AddInRegisterInsightModules Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to register InsightModules with the application.

            For each new type of InsightModule, it is registered with the[AddInInsightModuleRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_InsightModuleRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)