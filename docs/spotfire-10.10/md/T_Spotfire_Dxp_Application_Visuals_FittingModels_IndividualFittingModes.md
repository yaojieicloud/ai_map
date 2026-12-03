# IndividualFittingModes Enumeration

| IndividualFittingModes Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The visualization features to calculate curves for. Features may be combined,
            which will result in one curve per combination.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)