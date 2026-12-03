# ShapeSchemeTryGetShape Method

| ShapeSchemeTryGetShape Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get the shape for a given category.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ShapeScheme Class](T_Spotfire_Dxp_Application_Visuals_ShapeScheme.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)