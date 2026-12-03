# AddInFittingModelRegistrarRegisterT Method

| AddInFittingModelRegistrarRegisterT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a new fitting model factory.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInFittingModelRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_FittingModelRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)