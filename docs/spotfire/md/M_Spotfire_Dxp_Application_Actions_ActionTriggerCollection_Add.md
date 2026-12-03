# ActionTriggerCollectionAdd Method

| ActionTriggerCollectionAdd Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds an action trigger that executes the script described byinvocationwhen the

            user activates it.Namespace:[Spotfire.Dxp.Application.Actions](N_Spotfire_Dxp_Application_Actions.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ActionTrigger Add( ActionTriggerAccessPointDisplay accessPoint, ActionModScriptInvocation invocation )
```

##### Parameters
accessPointType:[Spotfire.Dxp.Application.ActionsActionTriggerAccessPointDisplay](T_Spotfire_Dxp_Application_Actions_ActionTriggerAccessPointDisplay.md)Where on the visualization the trigger is displayed.invocationType:[Spotfire.Dxp.Application.ModsActionModScriptInvocation](T_Spotfire_Dxp_Application_Mods_ActionModScriptInvocation.md)The action mod script to execute.
##### Return Value
Type:[ActionTrigger](T_Spotfire_Dxp_Application_Actions_ActionTrigger.md)The added trigger.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifinvocationisnull. |
| ArgumentException | IfaccessPointis not a defined value. |
| InvalidOperationException | If the action mod or the script referenced byinvocationcannot be resolved. |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[ActionTriggerCollection Class](T_Spotfire_Dxp_Application_Actions_ActionTriggerCollection.md)[Spotfire.Dxp.Application.Actions Namespace](N_Spotfire_Dxp_Application_Actions.md)