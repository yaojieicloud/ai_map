# ColoringCollectionAddMapping Method

| ColoringCollectionAddMapping Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a mapping between the specified[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)instance and the specified[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)value. This means that the specified category will be colored by the specified

            coloring.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColoringCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)