# CalculationSettingsGetAdditionalNeedsRefreshTriggers Method

| CalculationSettingsGetAdditionalNeedsRefreshTriggers Method | Spotfire 15.1 API Reference |
| --- | --- |
If a subclass has additional dependencies besides those added to the baseclass this method can

            be overridden to indicate when the input to the calculation has changed to warrant an invalidation

            or recalculation depending on UpdateBehavior. This will trigger the Calculation.NeedsRefresh property.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual Trigger[] GetAdditionalNeedsRefreshTriggers()
```

##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)The triggers that indicate that input has changed.
## Remarks

---
Note that these are in addition to the built in triggers for columns, selections etc.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)