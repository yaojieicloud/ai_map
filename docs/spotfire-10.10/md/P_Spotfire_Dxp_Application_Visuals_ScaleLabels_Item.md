# ScaleLabelsItem Property

| ScaleLabelsItem Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the[ScaleLabelsLevelSettings](T_Spotfire_Dxp_Application_Visuals_ScaleLabelsLevelSettings.md)corresponding to the indicated expression.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ScaleLabelsLevelSettings this[ string expressionDisplayName ] { get; }
```

##### Parameters
expressionDisplayNameType:SystemStringThe display name of an expression on the[ScaleAxis](T_Spotfire_Dxp_Application_Visuals_ScaleAxis.md)which owns this setting.
##### Return Value
Type:[ScaleLabelsLevelSettings](T_Spotfire_Dxp_Application_Visuals_ScaleLabelsLevelSettings.md)The[ScaleLabelsLevelSettings](T_Spotfire_Dxp_Application_Visuals_ScaleLabelsLevelSettings.md)corresponding to the indicated expression.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ScaleLabels Class](T_Spotfire_Dxp_Application_Visuals_ScaleLabels.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)