# ShapeAxis3DShapeMap Property

| ShapeAxis3DShapeMap Property | Spotfire 15.1 API Reference |
| --- | --- |
Controls the shape for a specific data value.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ShapeMap3D ShapeMap { get; }
```

##### Property Value
Type:[ShapeMap3D](T_Spotfire_Dxp_Application_Visuals_ShapeMap3D.md)
## Examples

---
The following example snippet shows how to set shapes for specific values.C#
```csharp
// Set shape by the column named Fruit. scatterPlot3D.ShapeAxis.Expression = "<Fruit>" // Set the shape on each fruit scatterPlot3D.ShapeAxis.ShapeMap["Apple"] = Shapes3D.Cube; scatterPlot3D.ShapeAxis.ShapeMap["Pear"] = Shapes3D.Sphere;
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ShapeAxis3D Class](T_Spotfire_Dxp_Application_Visuals_ShapeAxis3D.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)