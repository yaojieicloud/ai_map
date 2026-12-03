# NotificationServiceAddInformationNotificationWithActions Method

| NotificationServiceAddInformationNotificationWithActions Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a notification on information level with the specifiedactionsthat can be taken by the user.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void AddInformationNotificationWithActions( string title, string summary, string details, params NotificationAction[] actions )
```

##### Parameters
titleType:SystemStringThe title of the notification.summaryType:SystemStringThe summary of the notification, may be null.detailsType:SystemStringThe details of the notification, may be null.actionsType:[Spotfire.Dxp.Framework.ApplicationModelNotificationAction](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction.md)The actions that are made available to the user for the notification.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[NotificationService Class](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)