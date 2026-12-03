# NotificationAction Class

| NotificationAction Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents an action that can be made on a notification created with the[NotificationService](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationService.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelNotificationActionNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class NotificationAction
```

The NotificationAction type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DismissWhenInvoked](P_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction_DismissWhenInvoked.md) | Gets a value indicating whether the notification shall be closed when the action is invoked. |
|   | [LongText](P_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction_LongText.md) | Gets the long text. This is the text to use for tooltips or as text on links and buttons when rendering this action in contexts where space is not restricted. Such as in the notification dialog. |
|   | [Text](P_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction_Text.md) | Gets the text. This is the text to use on links and buttons when rendering this action in space restricted contexts. Such as in cards in the notification fly-out. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Create(String, Action)](M_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction_Create.md) | Creates a NotificationAction with the specified text and action that can be invoked by the user. |
|   | [Create(String, String, Boolean, Action)](M_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction_Create_1.md) | Creates a NotificationAction with the specified text and action that can be invoked by the user. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Invoke](M_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction_Invoke.md) | Invokes the action specified when this instance was created. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)[Spotfire.Dxp.Framework.ApplicationModelNotificationService](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationService.md)