# AddInRegisterViews Method

| AddInRegisterViews Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to register views for model objects such as tools.

            Each new view is registered with the[AddInViewRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ViewRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual void RegisterViews( AddInViewRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInViewRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ViewRegistrar.md)Object responsible for registering new views.
## Remarks

---
The view can later be created by using the[ViewRegistry](T_Spotfire_Dxp_Framework_ApplicationModel_ViewRegistry.md).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)