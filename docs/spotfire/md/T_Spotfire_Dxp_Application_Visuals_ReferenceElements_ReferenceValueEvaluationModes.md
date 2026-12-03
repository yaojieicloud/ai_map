# ReferenceValueEvaluationModes Enumeration

| ReferenceValueEvaluationModes Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Controls for which subsets of the data a reference value is computed.Namespace:[Spotfire.Dxp.Application.Visuals.ReferenceElements](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[PersistenceVersionAttribute(68, 0)] [FlagsAttribute] public enum ReferenceValueEvaluationModes
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | None | 0 | Compute over all data. |
|   | Color | 1 | Compute for each color. |
|   | Trellis | 2 | Compute for each trellis panel. |
|   | Category | 4 | Compute for each value of a categorical X or Y axis. |
|   | All | 7 | Compute for all combinations. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ReferenceElements Namespace](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)