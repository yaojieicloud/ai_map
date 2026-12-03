# ShapeMapTryGetShape Method

| ShapeMapTryGetShape Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the shape for a given category, returningtrueupon success.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetShape( CategoryKey category, out MarkerShape shape )
```

##### Parameters
categoryType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)A[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)object identifying the category.shapeType:[Spotfire.Dxp.Application.VisualsMarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)When this method returns, contains the shape associated with 

            the specified category, if one is found; otherwisenull.
##### Return Value
Type:Booleantrueif this instance contains a shape for the specified category; otherwise,false.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ShapeMap Class](T_Spotfire_Dxp_Application_Visuals_ShapeMap.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)