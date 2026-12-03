# CategoricalColorRuleItem Property (CategoryKey)

| CategoricalColorRuleItem Property (CategoryKey) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the color for a category.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CategoricalColorRule Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_CategoricalColorRule.md)Item Overload[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)[CategoricalColorRuleSetColors(IEnumerableColor)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_CategoricalColorRule_SetColors.md)