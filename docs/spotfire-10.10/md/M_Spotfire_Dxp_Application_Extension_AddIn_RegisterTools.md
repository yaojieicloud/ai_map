# AddInRegisterTools Method

| AddInRegisterTools Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to extend the application with new tools.

            Each new tool should inherit from[CustomToolTContext](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md), 

            and is then registered with the[AddInToolRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ToolRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual void RegisterTools( AddInToolRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInToolRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ToolRegistrar.md)Object responsible for registering new tools.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)