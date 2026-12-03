# BoxPlotReferencePointMarkerShape Property

| BoxPlotReferencePointMarkerShape Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the marker shape.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BoxPlotReferencePoint Class](T_Spotfire_Dxp_Application_Visuals_BoxPlotReferencePoint.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)