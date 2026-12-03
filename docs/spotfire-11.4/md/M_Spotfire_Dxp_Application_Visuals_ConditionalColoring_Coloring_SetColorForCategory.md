# ColoringSetColorForCategory Method

| ColoringSetColorForCategory Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets a color for the given category in this[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md). This will be set in a[CategoricalColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_CategoricalColorRule.md)in this collection. If no such rule is available when this methods is run,

            it will be added.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Coloring Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)