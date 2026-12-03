# ShapeAxis3DShapeMap Property

| ShapeAxis3DShapeMap Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Controls the shape for a specific data value.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ShapeAxis3D Class](T_Spotfire_Dxp_Application_Visuals_ShapeAxis3D.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)