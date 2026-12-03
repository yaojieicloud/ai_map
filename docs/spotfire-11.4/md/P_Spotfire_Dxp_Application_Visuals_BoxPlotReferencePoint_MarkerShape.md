# BoxPlotReferencePointMarkerShape Property

| BoxPlotReferencePointMarkerShape Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the marker shape.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BoxPlotReferencePoint Class](T_Spotfire_Dxp_Application_Visuals_BoxPlotReferencePoint.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)