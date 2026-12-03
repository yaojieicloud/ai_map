# UserContextRole Enumeration

| UserContextRole Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
The administrative roles for the user.

            These are connected to the special user groups in the Spotfire Server.

            For more information about the specific roles, see section

            "Roles and special groups" or "System groups" in Spotfire Server manual.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public enum Role
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Administrator | 0 | The administrator role. Users with this role will also automatically have all other roles exceptScriptAuthorAdministratorandCustomQueryAuthor. |
|   | DeploymentAdministrator | 1 | Members of this role are allowed to deploy deployments and packages to the server. |
|   | DiagnosticsAdministrator | 2 | Members of this role are allowed to access monitoring and diagnostics information, like logs. |
|   | LibraryAdministrator | 3 | The library administrator role. |
|   | ScheduledUpdatesExecutor | 4 | Members of this role are allowed to execute Scheduled Updates jobs. |
|   | SchedulingAndRoutingAdministrator | 5 | Role for administrating scheduling and routing in Spotfire server. |
|   | AutomationServicesExecutor | 6 | Members of this role are allowed to schedule and execute Automation Services jobs. |
|   | ScriptAuthorAdministrator | 7 | Members of this role are allowed to save trusted scripts to the library. |
|   | CustomQueryAuthor | 8 | Members of this role are allowed to create trusted queries for data access to the library. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)