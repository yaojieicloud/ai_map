# AddInRegisterViews Method

| AddInRegisterViews Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to register views for model objects such as tools.

            Each new view is registered with the[AddInViewRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ViewRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)