# ShapeMap3DItem Property (CategoryKey)

| ShapeMap3DItem Property (CategoryKey) | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the shape for a category.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ShapeMap3D Class](T_Spotfire_Dxp_Application_Visuals_ShapeMap3D.md)Item Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)