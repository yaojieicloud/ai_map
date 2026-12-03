# AddInRegisterTypeBindings Method

| AddInRegisterTypeBindings Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to register type bindings used to resolve backward 

            compatibility deserialization issues for .dxp files.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual void RegisterTypeBindings( AddInPersistenceManagerRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInPersistenceManagerRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar.md)The persistence manager registrar that is responsible

            for registering all the type bindings.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)