# PieChartVisualAttributesLabelPercentageDecimalDigits Property

| PieChartVisualAttributesLabelPercentageDecimalDigits Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the number of decimal digits for percentages.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PieChartVisualAttributes Class](T_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)