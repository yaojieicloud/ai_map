# AddInRegisterValueRenderers Method

| AddInRegisterValueRenderers Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to register value renderer producers with the application.

            For each new type of value renderer producer, a[ValueRendererFactory](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md)is registered with the[AddInValueRendererRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ValueRendererRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual void RegisterValueRenderers( AddInValueRendererRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInValueRendererRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ValueRendererRegistrar.md)Object responsible for registering new value renderers.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)