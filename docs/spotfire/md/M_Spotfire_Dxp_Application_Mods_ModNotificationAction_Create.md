# ModNotificationActionCreate Method (String, ActionModScriptInvocation)

| ModNotificationActionCreate Method (String, ActionModScriptInvocation) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a[ModNotificationAction](T_Spotfire_Dxp_Application_Mods_ModNotificationAction.md)with the specifiedtextthat executes the

            specifiedinvocationwhen invoked by the user.Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static ModNotificationAction Create( string text, ActionModScriptInvocation invocation )
```

##### Parameters
textType:SystemStringThe text to use on links, buttons and tooltips when rendering this action.invocationType:[Spotfire.Dxp.Application.ModsActionModScriptInvocation](T_Spotfire_Dxp_Application_Mods_ActionModScriptInvocation.md)The script invocation to execute when the user clicks the link or button rendered for this instance.
##### Return Value
Type:[ModNotificationAction](T_Spotfire_Dxp_Application_Mods_ModNotificationAction.md)A new[ModNotificationAction](T_Spotfire_Dxp_Application_Mods_ModNotificationAction.md)instance.
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[ModNotificationAction Class](T_Spotfire_Dxp_Application_Mods_ModNotificationAction.md)Create Overload[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)