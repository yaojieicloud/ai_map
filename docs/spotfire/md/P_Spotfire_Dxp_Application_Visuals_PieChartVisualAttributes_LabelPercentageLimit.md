# PieChartVisualAttributesLabelPercentageLimit Property

| PieChartVisualAttributesLabelPercentageLimit Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating the limit for label percentage. 

            Labels with a percentage above this value will be rendered.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int LabelPercentageLimit { get; set; }
```

##### Property Value
Type:Int32
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if a negative value is supplied. |

## Remarks

---
The value should be in the interval [0, 100].

            An exception is thrown if negative.

            Values greater than 100 are set to 100.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PieChartVisualAttributes Class](T_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)