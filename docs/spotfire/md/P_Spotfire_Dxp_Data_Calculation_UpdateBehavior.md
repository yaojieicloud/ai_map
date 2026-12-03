# CalculationUpdateBehavior Property

| CalculationUpdateBehavior Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the[CalculationUpdateBehavior](T_Spotfire_Dxp_Data_CalculationUpdateBehavior.md)of the calculation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public CalculationUpdateBehavior UpdateBehavior { get; }
```

##### Property Value
Type:[CalculationUpdateBehavior](T_Spotfire_Dxp_Data_CalculationUpdateBehavior.md)
## Remarks

---
This determines whether the calculation should be reexecuted immediately when dependencies change or just 

            indicate their need of refresh. Note that columns residing in a normal table will also be asked to recalculate

            themselves when the rowcount of their table changes regardless of their normal UpdateBehavior. 

            Note that automatic update behavior does not apply to filterdependencies which will never cause an automatic update.

            If filterdependencies are used it is recommended to use Invalidate behavior instead to ensure

            a smooth user experience when filtering.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Calculation Class](T_Spotfire_Dxp_Data_Calculation.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)