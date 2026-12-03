# ShapeMap3DItem Property (CategoryKey)

| ShapeMap3DItem Property (CategoryKey) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the shape for a category.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Shape3D this[ CategoryKey category ] { get; set; }
```

##### Parameters
categoryType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)The category.
##### Return Value
Type:[Shape3D](T_Spotfire_Dxp_Application_Visuals_Shape3D.md)The shape for the category.
## Examples

---
The following sample shows how to set the shape for the categories

            "male" and "female":C#
```csharp
plot.ShapeAxis.ShapeMap[new CategoryKey("male")] = Shapes3D.Cube; plot.ShapeAxis.ShapeMap[new CategoryKey("female")] = Shapes3D.Sphere;
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ShapeMap3D Class](T_Spotfire_Dxp_Application_Visuals_ShapeMap3D.md)Item Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)