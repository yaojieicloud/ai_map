# IndividualFittingModes Enumeration

| IndividualFittingModes Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
The visualization features to calculate curves for. Features may be combined,
            which will result in one curve per combination.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[PersistenceVersionAttribute(3, 0)] [FlagsAttribute] public enum IndividualFittingModes
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | None | 0 | One curve, regardless of visualization features. |
|   | Color | 1 | One curve per color. |
|   | Trellis | 2 | One curve per trellis panel. |
|   | Shape | 4 | One curve per shape. |
|   | Line | 8 | One curve per line. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)