# ColoringCollectionGetCategoriesForColoring Method

| ColoringCollectionGetCategoriesForColoring Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)values that are mapped to the specified[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md), otherwise an empty list.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColoringCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)