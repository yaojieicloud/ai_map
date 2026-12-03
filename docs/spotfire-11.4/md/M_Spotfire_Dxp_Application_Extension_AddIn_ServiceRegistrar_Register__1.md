# AddInServiceRegistrarRegisterTService Method

| AddInServiceRegistrarRegisterTService Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a new service.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Register<TService>( TService serviceImplementation ) where TService : class
```

##### Parameters
serviceImplementationType:TServiceThe service implementation.
##### Type Parameters
TService
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInServiceRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_ServiceRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)