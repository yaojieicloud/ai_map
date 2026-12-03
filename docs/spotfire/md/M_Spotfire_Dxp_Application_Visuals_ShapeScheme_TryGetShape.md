# ShapeSchemeTryGetShape Method

| ShapeSchemeTryGetShape Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the shape for a given category.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetShape( CategoryKey key, out MarkerShape shape )
```

##### Parameters
keyType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)The category key.shapeType:[Spotfire.Dxp.Application.VisualsMarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)The shape.
##### Return Value
Type:Booleantrueif a shape was found; otherwisefalse.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ShapeScheme Class](T_Spotfire_Dxp_Application_Visuals_ShapeScheme.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)