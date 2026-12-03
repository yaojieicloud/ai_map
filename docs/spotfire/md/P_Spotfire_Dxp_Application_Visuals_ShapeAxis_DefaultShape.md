# ShapeAxisDefaultShape Property

| ShapeAxisDefaultShape Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the default shape.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public MarkerShape DefaultShape { get; set; }
```

##### Property Value
Type:[MarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)The default shape.
## Examples

---
The following example snippet shows how to set the default marker shape for a scatter plot to five-pointed stars.C#
```csharp
scatterPlot.ShapeAxis.DefaultShape = new MarkerShape(MarkerType.StarFive);
```

The following example snippet shows how to set the default marker shape for a map chart to circles.
C#
```csharp
MarkerLayer markerLayer = mapChart.AddMarkerLayer(); markerLayer.MarkerShapeAxis.DefaultShape = new MarkerShape(MarkerType.Circle);
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ShapeAxis Class](T_Spotfire_Dxp_Application_Visuals_ShapeAxis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)