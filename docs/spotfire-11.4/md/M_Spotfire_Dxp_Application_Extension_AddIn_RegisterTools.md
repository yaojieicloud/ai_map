# AddInRegisterTools Method

| AddInRegisterTools Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to extend the application with new tools.

            Each new tool should inherit from[CustomToolTContext](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md), 

            and is then registered with the[AddInToolRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ToolRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)