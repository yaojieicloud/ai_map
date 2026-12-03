# AddInRegisterFittingModels Method

| AddInRegisterFittingModels Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to register custom fitting models with the

            application.

            For each new type of fitting model, aFittingModelFactoryis registered

            with the[AddInFittingModelRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_FittingModelRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual void RegisterFittingModels( AddInFittingModelRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInFittingModelRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_FittingModelRegistrar.md)Object responsible for registering new fitting models.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)