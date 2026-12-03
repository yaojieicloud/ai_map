# NotificationServiceAddInformationNotification Method

| NotificationServiceAddInformationNotification Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Add a notification that contains information.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void AddInformationNotification( string title, string summary, string details )
```

##### Parameters
titleType:SystemStringThe title of the notification.summaryType:SystemStringThe summary of the notification, may be null.detailsType:SystemStringThe details of the notification, may be null.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the title is null or the empty string. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[NotificationService Class](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)