# CategoricalColorRuleItem Property (CategoryKey)

| CategoricalColorRuleItem Property (CategoryKey) | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the color for a category.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Color this[ CategoryKey category ] { get; set; }
```

##### Parameters
categoryType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)The category.
##### Return Value
Type:ColorThe color for the category.
## Examples

---
The following sample shows how to set the color for the categories

            "male" and "female":C#
```csharp
plot.ColorAxis.Categorical.ColorMap[new CategoryKey("male")] = Color.Blue; plot.ColorAxis.Categorical.ColorMap[new CategoryKey("female")] = Color.Red;
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CategoricalColorRule Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_CategoricalColorRule.md)Item Overload[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)[CategoricalColorRuleSetColors(IEnumerableColor)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_CategoricalColorRule_SetColors.md)