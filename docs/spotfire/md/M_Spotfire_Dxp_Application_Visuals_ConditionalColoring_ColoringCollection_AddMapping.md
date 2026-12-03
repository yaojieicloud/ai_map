# ColoringCollectionAddMapping Method

| ColoringCollectionAddMapping Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a mapping between the specified[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)instance and the specified[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)value. This means that the specified category will be colored by the specified

            coloring.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void AddMapping( CategoryKey category, Coloring coloring )
```

##### Parameters
categoryType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)The category.coloringType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringColoring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)The coloring.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the specified[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)instance is not a descendant of this[ColoringCollection](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection.md). |
| ArgumentNullException | Thrown ifcategoryisnull. |
| ArgumentNullException | Thrown ifcoloringisnull. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColoringCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)