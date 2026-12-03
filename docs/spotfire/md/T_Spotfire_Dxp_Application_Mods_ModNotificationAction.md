# ModNotificationAction Class

| ModNotificationAction Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents an action on a notification created from an action mod. When the user invokes the action the

            associated[ActionModScriptInvocation](T_Spotfire_Dxp_Application_Mods_ActionModScriptInvocation.md)is executed. This is the action mod counterpart of[NotificationAction](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction.md), which cannot be created from an

            action mod because it wraps a delegate.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ModsModNotificationActionNamespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class ModNotificationAction
```

The ModNotificationAction type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Create(String, ActionModScriptInvocation)](M_Spotfire_Dxp_Application_Mods_ModNotificationAction_Create.md) | Creates a ModNotificationAction with the specified text that executes the specified invocation when invoked by the user. |
|   | [Create(String, String, Boolean, ActionModScriptInvocation)](M_Spotfire_Dxp_Application_Mods_ModNotificationAction_Create_1.md) | Creates a ModNotificationAction with the specified text that executes the specified invocation when invoked by the user. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)[Spotfire.Dxp.Application.ModsActionModScriptInvocation](T_Spotfire_Dxp_Application_Mods_ActionModScriptInvocation.md)