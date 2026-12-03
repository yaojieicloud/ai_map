# PieChartVisualAttributesLabelPercentageDecimalDigits Property

| PieChartVisualAttributesLabelPercentageDecimalDigits Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the number of decimal digits for percentages.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int LabelPercentageDecimalDigits { get; set; }
```

##### Property Value
Type:Int32The number of percentage decimal digits.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if a value outside the interval [0, 6] is supplied. |

## Remarks

---
The value should be in the interval [0, 6].
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PieChartVisualAttributes Class](T_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)