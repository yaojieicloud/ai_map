# CalculationUpdateBehavior Property

| CalculationUpdateBehavior Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the[CalculationUpdateBehavior](T_Spotfire_Dxp_Data_CalculationUpdateBehavior.md)of the calculation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Calculation Class](T_Spotfire_Dxp_Data_Calculation.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)