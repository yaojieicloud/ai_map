# BoxPlotReferencePointMarkerShape Property

| BoxPlotReferencePointMarkerShape Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the marker shape.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public MarkerShape MarkerShape { get; set; }
```

##### Property Value
Type:[MarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)The shape to use.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | valueis null or has an unsupported MarkerType property. Unsupported values are MarkerType.Circle and MarkerType.Square, which are reserved for other purposes. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[BoxPlotReferencePoint Class](T_Spotfire_Dxp_Application_Visuals_BoxPlotReferencePoint.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)