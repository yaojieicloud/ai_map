# ActionTriggerCollectionRemove Method

| ActionTriggerCollectionRemove Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes the specifiedtriggerfrom this collection.Namespace:[Spotfire.Dxp.Application.Actions](N_Spotfire_Dxp_Application_Actions.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Remove( ActionTrigger trigger )
```

##### Parameters
triggerType:[Spotfire.Dxp.Application.ActionsActionTrigger](T_Spotfire_Dxp_Application_Actions_ActionTrigger.md)The trigger to remove.
##### Return Value
Type:Booleantrueif the trigger was removed, otherwisefalse.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Iftriggerisnull. |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[ActionTriggerCollection Class](T_Spotfire_Dxp_Application_Actions_ActionTriggerCollection.md)[Spotfire.Dxp.Application.Actions Namespace](N_Spotfire_Dxp_Application_Actions.md)