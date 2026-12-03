# AddInFittingModelRegistrarRegisterT Method

| AddInFittingModelRegistrarRegisterT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Registers a new fitting model factory.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Register<T>( CustomFittingModelFactory<T> factory ) where T : CustomFittingModel
```

##### Parameters
factoryType:[Spotfire.Dxp.Application.ExtensionCustomFittingModelFactory](T_Spotfire_Dxp_Application_Extension_CustomFittingModelFactory_1.md)TA fitting model factory.
##### Type Parameters
T
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddInFittingModelRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_FittingModelRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)