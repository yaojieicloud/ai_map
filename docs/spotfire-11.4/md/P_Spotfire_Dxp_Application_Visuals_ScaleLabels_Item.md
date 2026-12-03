# ScaleLabelsItem Property

| ScaleLabelsItem Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the[ScaleLabelsLevelSettings](T_Spotfire_Dxp_Application_Visuals_ScaleLabelsLevelSettings.md)corresponding to the indicated expression.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ScaleLabels Class](T_Spotfire_Dxp_Application_Visuals_ScaleLabels.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)