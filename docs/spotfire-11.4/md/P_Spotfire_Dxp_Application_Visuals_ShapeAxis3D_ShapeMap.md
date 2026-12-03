# ShapeAxis3DShapeMap Property

| ShapeAxis3DShapeMap Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Controls the shape for a specific data value.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ShapeAxis3D Class](T_Spotfire_Dxp_Application_Visuals_ShapeAxis3D.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)