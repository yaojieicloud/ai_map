# Measure Enumeration

| Measure Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
All possible output columns from the[DataRelationshipsCalculation](T_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculation.md). Used to get a specific column from the[TryGetColumn(Measure, DataColumn)](M_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculationResults_TryGetColumn.md)methodNamespace:[Spotfire.Dxp.Application.Calculations.DataRelationships](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public enum Measure
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Y | 0 | Y |
|   | X | 1 | X |
|   | PValue | 2 | PValue |
|   | FStat | 3 | FStat |
|   | S2Btwn | 4 | S2Btwn |
|   | S2Wthn | 5 | S2Wthn |
|   | DfBtwn | 6 | DfBtwn |
|   | DfWthn | 7 | DfWthn |
|   | Chi2Stat | 8 | Chi2Stat |
|   | Df | 9 | Df |
|   | HStat | 10 | HStat |
|   | RSq | 11 | RSq, the squared value of R |
|   | N | 12 | Number of valid pairs. |
|   | R | 13 | R, correlation or rank correlation |
|   | a | 14 | a, method-specific (e.g. intercept for linear regression) |
|   | b | 15 | b, method-specific (e.g. slope for linear regression) |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations.DataRelationships Namespace](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)