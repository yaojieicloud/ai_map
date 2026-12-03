# AddInRegisterViews Method

| AddInRegisterViews Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to register views for model objects such as tools.

            Each new view is registered with the[AddInViewRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ViewRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)