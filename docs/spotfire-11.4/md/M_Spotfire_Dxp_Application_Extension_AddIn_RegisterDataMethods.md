# AddInRegisterDataMethods Method

| AddInRegisterDataMethods Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to extend the application with new data methods (e.g. aggregation methods).

            For each new data method, it is registered

            with the[AddInDataMethodRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataMethodRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)