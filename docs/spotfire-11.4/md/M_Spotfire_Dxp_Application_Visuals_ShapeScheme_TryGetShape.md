# ShapeSchemeTryGetShape Method

| ShapeSchemeTryGetShape Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the shape for a given category.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ShapeScheme Class](T_Spotfire_Dxp_Application_Visuals_ShapeScheme.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)