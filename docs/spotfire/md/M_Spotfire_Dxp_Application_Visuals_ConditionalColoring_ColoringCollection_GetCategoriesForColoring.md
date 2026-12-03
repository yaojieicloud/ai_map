# ColoringCollectionGetCategoriesForColoring Method

| ColoringCollectionGetCategoriesForColoring Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)values that are mapped to the specified[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md), otherwise an empty list.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColoringCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)