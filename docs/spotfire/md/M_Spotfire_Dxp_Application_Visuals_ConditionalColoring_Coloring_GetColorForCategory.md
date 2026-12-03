# ColoringGetColorForCategory Method

| ColoringGetColorForCategory Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the categorical color for the given category. The color is taken from the current[CategoricalColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_CategoricalColorRule.md),

            or if no such rule is available the DefaultColor of this[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)is returned.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Color GetColorForCategory( CategoryKey category )
```

##### Parameters
categoryType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)The category to get a color for.
##### Return Value
Type:ColorA Color for the given category.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Coloring Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)