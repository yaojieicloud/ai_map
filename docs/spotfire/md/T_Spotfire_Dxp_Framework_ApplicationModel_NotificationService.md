# NotificationService Class

| NotificationService Class | Spotfire 15.1 API Reference |
| --- | --- |
This service contains a list of notifications that contains information that the user might want to know.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelNotificationServiceNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class NotificationService
```

The NotificationService type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddErrorNotification](M_Spotfire_Dxp_Framework_ApplicationModel_NotificationService_AddErrorNotification.md) | Add a notification that contains an error. |
|   | [AddErrorNotificationWithActions](M_Spotfire_Dxp_Framework_ApplicationModel_NotificationService_AddErrorNotificationWithActions.md) | Adds a notification on error level with the specified actions that can be taken by the user. |
|   | [AddInformationNotification](M_Spotfire_Dxp_Framework_ApplicationModel_NotificationService_AddInformationNotification.md) | Add a notification that contains information. |
|   | [AddInformationNotificationWithActions](M_Spotfire_Dxp_Framework_ApplicationModel_NotificationService_AddInformationNotificationWithActions.md) | Adds a notification on information level with the specified actions that can be taken by the user. |
|   | [AddWarningNotification](M_Spotfire_Dxp_Framework_ApplicationModel_NotificationService_AddWarningNotification.md) | Add a notification that contains a warning. |
|   | [AddWarningNotificationWithActions](M_Spotfire_Dxp_Framework_ApplicationModel_NotificationService_AddWarningNotificationWithActions.md) | Adds a notification on warning level with the specified actions that can be taken by the user. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Extension Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddErrorNotificationWithActions](M_Spotfire_Dxp_Application_ClearScript_ActionModApiExtensions_AddErrorNotificationWithActions.md) | Adds a notification on error level with the specified actions that execute action mod scripts when invoked by the user.(Defined by[ActionModApiExtensions](T_Spotfire_Dxp_Application_ClearScript_ActionModApiExtensions.md).) |
|   | [AddInformationNotificationWithActions](M_Spotfire_Dxp_Application_ClearScript_ActionModApiExtensions_AddInformationNotificationWithActions.md) | Adds a notification on information level with the specified actions that execute action mod scripts when invoked by the user.(Defined by[ActionModApiExtensions](T_Spotfire_Dxp_Application_ClearScript_ActionModApiExtensions.md).) |
|   | [AddWarningNotificationWithActions](M_Spotfire_Dxp_Application_ClearScript_ActionModApiExtensions_AddWarningNotificationWithActions.md) | Adds a notification on warning level with the specified actions that execute action mod scripts when invoked by the user.(Defined by[ActionModApiExtensions](T_Spotfire_Dxp_Application_ClearScript_ActionModApiExtensions.md).) |
Top
## Remarks

---
The notifications will show up in the status bar of the application.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)