# ActionModApiExtensionsAddInformationNotificationWithActions Method

| ActionModApiExtensionsAddInformationNotificationWithActions Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a notification on information level with the specifiedactionsthat execute action

            mod scripts when invoked by the user.Namespace:[Spotfire.Dxp.Application.ClearScript](N_Spotfire_Dxp_Application_ClearScript.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static void AddInformationNotificationWithActions( this NotificationService thisNotificationService, string title, string summary, string details, params ModNotificationAction[] actions )
```

##### Parameters
thisNotificationServiceType:[Spotfire.Dxp.Framework.ApplicationModelNotificationService](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationService.md)The notification service.titleType:SystemStringThe title of the notification.summaryType:SystemStringThe summary of the notification, may be null.detailsType:SystemStringThe details of the notification, may be null.actionsType:[Spotfire.Dxp.Application.ModsModNotificationAction](T_Spotfire_Dxp_Application_Mods_ModNotificationAction.md)The actions that are made available to the user for the notification.
##### Usage Note
In Visual Basic and C#, you can call this method as an instance method on any object of type[NotificationService](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationService.md). When you use instance method syntax to call this method, omit the first parameter. For more information, seeExtension Methods (Visual Basic)orExtension Methods (C# Programming Guide).
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[ActionModApiExtensions Class](T_Spotfire_Dxp_Application_ClearScript_ActionModApiExtensions.md)[Spotfire.Dxp.Application.ClearScript Namespace](N_Spotfire_Dxp_Application_ClearScript.md)