# CalculationSettingsGetUpdateBehaviorTriggerCore Method

| CalculationSettingsGetUpdateBehaviorTriggerCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to provide a trigger which fire when the value of the UpdateBehavior changes.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual Trigger GetUpdateBehaviorTriggerCore()
```

##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)A trigger which fire when the value of the UpdateBehavior changes.
## Remarks

---
The default behavior is to never trigger.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)