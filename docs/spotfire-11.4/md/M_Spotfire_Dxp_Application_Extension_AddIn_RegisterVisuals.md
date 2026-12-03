# AddInRegisterVisuals Method

| AddInRegisterVisuals Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to extend the application with new visuals (e.g. plots).

            For each new type of visual, a[VisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory.md)is registered

            with the[AddInVisualRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_VisualRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual void RegisterVisuals( AddInVisualRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInVisualRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_VisualRegistrar.md)Object responsible for registering new visuals.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)