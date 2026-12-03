# ConditionValueType Enumeration

| ConditionValueType Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The ConditionValueType describes the type of a[ConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md).Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)