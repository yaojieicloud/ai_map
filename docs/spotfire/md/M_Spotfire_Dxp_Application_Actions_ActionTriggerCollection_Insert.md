# ActionTriggerCollectionInsert Method

| ActionTriggerCollectionInsert Method | Spotfire 15.1 API Reference |
| --- | --- |
Inserts an action trigger that executes the script described byinvocationwhen

            the user activates it, at the position given byindex. The position decides

            where the trigger is displayed in relation to the other triggers of the visualization.Namespace:[Spotfire.Dxp.Application.Actions](N_Spotfire_Dxp_Application_Actions.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ActionTrigger Insert( int index, ActionTriggerAccessPointDisplay accessPoint, ActionModScriptInvocation invocation )
```

##### Parameters
indexType:SystemInt32The position to insert the trigger at.accessPointType:[Spotfire.Dxp.Application.ActionsActionTriggerAccessPointDisplay](T_Spotfire_Dxp_Application_Actions_ActionTriggerAccessPointDisplay.md)Where on the visualization the trigger is displayed.invocationType:[Spotfire.Dxp.Application.ModsActionModScriptInvocation](T_Spotfire_Dxp_Application_Mods_ActionModScriptInvocation.md)The action mod script to execute.
##### Return Value
Type:[ActionTrigger](T_Spotfire_Dxp_Application_Actions_ActionTrigger.md)The inserted trigger.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifinvocationisnull. |
| ArgumentException | IfaccessPointis not a defined value. |
| ArgumentOutOfRangeException | Ifindexis outside of the range[0, Count]. |
| InvalidOperationException | If the action mod or the script referenced byinvocationcannot be resolved. |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[ActionTriggerCollection Class](T_Spotfire_Dxp_Application_Actions_ActionTriggerCollection.md)[Spotfire.Dxp.Application.Actions Namespace](N_Spotfire_Dxp_Application_Actions.md)