# AddInToolRegistrarRegisterTContext Method (CustomToolTContext, CustomMenuGroup)

| AddInToolRegistrarRegisterTContext Method (CustomToolTContext, CustomMenuGroup) | Spotfire 15.1 API Reference |
| --- | --- |
Registers a new tool in the specified menu group.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddInToolRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_ToolRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)