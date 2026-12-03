# ShapeAxisDefaultShape Property

| ShapeAxisDefaultShape Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the default shape.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ShapeAxis Class](T_Spotfire_Dxp_Application_Visuals_ShapeAxis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)