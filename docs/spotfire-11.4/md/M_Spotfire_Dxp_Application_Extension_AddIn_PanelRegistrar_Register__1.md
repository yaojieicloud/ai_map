# AddInPanelRegistrarRegisterT Method

| AddInPanelRegistrarRegisterT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a new panel factory.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Register<T>( CustomPanelFactory<T> factory ) where T : CustomPanel
```

##### Parameters
factoryType:[Spotfire.Dxp.Application.ExtensionCustomPanelFactory](T_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1.md)TA panel factory.
##### Type Parameters
T
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInPanelRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_PanelRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)