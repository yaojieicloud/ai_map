# CalculationUpdateBehavior Property

| CalculationUpdateBehavior Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the[CalculationUpdateBehavior](T_Spotfire_Dxp_Data_CalculationUpdateBehavior.md)of the calculation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Calculation Class](T_Spotfire_Dxp_Data_Calculation.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)