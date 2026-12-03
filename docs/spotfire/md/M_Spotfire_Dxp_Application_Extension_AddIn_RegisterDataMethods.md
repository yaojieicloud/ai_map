# AddInRegisterDataMethods Method

| AddInRegisterDataMethods Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to extend the application with new data methods (e.g. aggregation methods).

            For each new data method, it is registered

            with the[AddInDataMethodRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataMethodRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void RegisterDataMethods( AddInDataMethodRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInDataMethodRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataMethodRegistrar.md)Object responsible for registering new data methods.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)