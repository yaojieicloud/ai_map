# CalculationSettingsGetAdditionalIsValidTriggers Method

| CalculationSettingsGetAdditionalIsValidTriggers Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
If a subclass has additional dependencies besides those added to the baseclass this method can

            be overridden to indicate when the input to the calculation has changed/disappeared so the

            calculation can no longer produce a sensible result. This will trigger the Calculation.HasValidValue property

            and cause invalid columns to be output the next time the calculation is run.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual Trigger[] GetAdditionalIsValidTriggers()
```

##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)The triggers that indicate that the calculation can no longer be computed.
## Remarks

---
Note that these are in addition to the built in triggers for columns, selections etc.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)