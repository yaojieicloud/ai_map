# ReferenceLineWidth Property

| ReferenceLineWidth Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets or sets the width of this line.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[ReferenceLine Class](T_Spotfire_Dxp_Application_Visuals_ReferenceLine.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)