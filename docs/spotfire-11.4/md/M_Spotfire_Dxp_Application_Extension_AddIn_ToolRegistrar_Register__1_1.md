# AddInToolRegistrarRegisterTContext Method (CustomToolTContext)

| AddInToolRegistrarRegisterTContext Method (CustomToolTContext) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a new tool.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Register<TContext>( CustomTool<TContext> tool ) where TContext : class
```

##### Parameters
toolType:[Spotfire.Dxp.Application.ExtensionCustomTool](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md)TContextA tool.
##### Type Parameters
TContext
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInToolRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_ToolRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)