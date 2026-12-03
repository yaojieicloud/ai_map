# AddInToolRegistrarRegisterTContext Method (CustomToolTContext, CustomMenuGroup)

| AddInToolRegistrarRegisterTContext Method (CustomToolTContext, CustomMenuGroup) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Registers a new tool in the specified menu group.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Register<TContext>( CustomTool<TContext> tool, CustomMenuGroup menuGroup ) where TContext : class
```

##### Parameters
toolType:[Spotfire.Dxp.Application.ExtensionCustomTool](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md)TContextA tool.menuGroupType:[Spotfire.Dxp.Application.ExtensionCustomMenuGroup](T_Spotfire_Dxp_Application_Extension_CustomMenuGroup.md)The menu group to put the tool in.
##### Type Parameters
TContext
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddInToolRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_ToolRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)