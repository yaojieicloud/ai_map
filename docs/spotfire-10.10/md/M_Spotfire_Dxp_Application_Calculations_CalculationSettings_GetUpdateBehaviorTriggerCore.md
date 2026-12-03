# CalculationSettingsGetUpdateBehaviorTriggerCore Method

| CalculationSettingsGetUpdateBehaviorTriggerCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to provide a trigger which fire when the value of the UpdateBehavior changes.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)