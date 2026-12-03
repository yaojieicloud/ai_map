# NotificationActionCreate Method (String, Action)

| NotificationActionCreate Method (String, Action) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a[NotificationAction](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction.md)with the specifiedtextandactionthat can be invoked by the user.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static NotificationAction Create( string text, Action action )
```

##### Parameters
textType:SystemStringThe text to use on links, buttons and tooltips when rendering this action.actionType:SystemActionThe method to invoke when the user clicks the link or button rendered for this instance.
##### Return Value
Type:[NotificationAction](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction.md)A new[NotificationAction](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction.md)instance.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[NotificationAction Class](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction.md)Create Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)