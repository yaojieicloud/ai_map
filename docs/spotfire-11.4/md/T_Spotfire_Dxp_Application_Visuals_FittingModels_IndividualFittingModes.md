# IndividualFittingModes Enumeration

| IndividualFittingModes Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
The visualization features to calculate curves for. Features may be combined,
            which will result in one curve per combination.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)