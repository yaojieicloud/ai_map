# PieChartVisualAttributesMaxNumberOfLabels Property

| PieChartVisualAttributesMaxNumberOfLabels Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a value indicating max number of drawn labels.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public int MaxNumberOfLabels { get; set; }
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
The value should be in the interval [0, 200].

            An exception is thrown if negative.

            Values greater than 200 are set to 200.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PieChartVisualAttributes Class](T_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)