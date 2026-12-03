# ColoringSetColorForCategory Method

| ColoringSetColorForCategory Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets a color for the given category in this[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md). This will be set in a[CategoricalColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_CategoricalColorRule.md)in this collection. If no such rule is available when this methods is run,

            it will be added.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void SetColorForCategory( CategoryKey category, Color color )
```

##### Parameters
categoryType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)The category to set a color for.colorType:System.DrawingColorThe color to set for the category.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Coloring Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)