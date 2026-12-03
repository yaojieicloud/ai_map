# ColoringCollectionGetCategoriesForColoring Method

| ColoringCollectionGetCategoriesForColoring Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)values that are mapped to the specified[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md), otherwise an empty list.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IList<CategoryKey> GetCategoriesForColoring( Coloring coloring )
```

##### Parameters
coloringType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringColoring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)The coloring to get categories for.
##### Return Value
Type:IList[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)A list of the mapped[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)values, otherwise an empty list.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColoringCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)