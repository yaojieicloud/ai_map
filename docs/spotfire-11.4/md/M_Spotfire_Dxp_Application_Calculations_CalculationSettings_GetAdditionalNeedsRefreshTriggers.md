# CalculationSettingsGetAdditionalNeedsRefreshTriggers Method

| CalculationSettingsGetAdditionalNeedsRefreshTriggers Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
If a subclass has additional dependencies besides those added to the baseclass this method can

            be overridden to indicate when the input to the calculation has changed to warrant an invalidation

            or recalculation depending on UpdateBehavior. This will trigger the Calculation.NeedsRefresh property.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)