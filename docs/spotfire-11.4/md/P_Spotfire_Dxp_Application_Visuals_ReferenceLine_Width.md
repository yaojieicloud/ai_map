# ReferenceLineWidth Property

| ReferenceLineWidth Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets or sets the width of this line.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use FittingModels instead.")] public int Width { get; set; }
```

##### Property Value
Type:Int32A value between 1 and 10 indicating the thickness of this line.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | this property is set to a value outside the valid range [1, 10]. |

## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[ReferenceLine Class](T_Spotfire_Dxp_Application_Visuals_ReferenceLine.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)