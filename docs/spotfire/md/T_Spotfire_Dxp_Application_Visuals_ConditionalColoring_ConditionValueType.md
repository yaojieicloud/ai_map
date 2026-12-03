# ConditionValueType Enumeration

| ConditionValueType Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
The ConditionValueType describes the type of a[ConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md).Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[PersistenceVersionAttribute(6, 0)] public enum ConditionValueType
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | MinValue | 0 | Represents the minimum value in the current data range. |
|   | MaxValue | 1 | Represents the maximum value in the current data range. |
|   | AverageValue | 2 | Represents the average value of the current data range. |
|   | MedianValue | 3 | Represents the median value in the current data range. |
|   | Literal | 4 | Value is to be interpreted as a literal. |
|   | Percent | 5 | Value is to be interpreted as a percentage. |
|   | Percentile | 6 | Value is to be interpreted as a percentile. |
|   | Expression | 7 | Value is to be interpreted as an expression (string). |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)