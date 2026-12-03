# ColoringSetColorForCategory Method

| ColoringSetColorForCategory Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets a color for the given category in this[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md). This will be set in a[CategoricalColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_CategoricalColorRule.md)in this collection. If no such rule is available when this methods is run,

            it will be added.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Coloring Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)