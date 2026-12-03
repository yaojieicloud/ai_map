# CalculationSettingsUpdateBehavior Property

| CalculationSettingsUpdateBehavior Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the update behavior of the calculation.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract CalculationUpdateBehavior UpdateBehavior { get; }
```

##### Property Value
Type:[CalculationUpdateBehavior](T_Spotfire_Dxp_Data_CalculationUpdateBehavior.md)
## Remarks

---
This determines whether the calculation should be reexecuted immediately when dependencies change or just 

            indicate their need for manual refresh. Note that columns residing in a normal table will also be asked to recalculate

            themselves when the rowcount of their table changes regardless of their normal UpdateBehavior.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)