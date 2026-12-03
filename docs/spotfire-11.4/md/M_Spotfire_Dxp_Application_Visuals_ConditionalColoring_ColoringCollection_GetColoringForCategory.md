# ColoringCollectionGetColoringForCategory Method

| ColoringCollectionGetColoringForCategory Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)instance that is mapped to the specified[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)value, otherwise the default coloring for the category's data type.

            If no type can be established for the given category, or if no default has been set, null is returned.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Coloring GetColoringForCategory( CategoryKey category )
```

##### Parameters
categoryType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)The category.
##### Return Value
Type:[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)The mapped[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)instance, the default, or null when no default can be established.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifcategoryisnull. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColoringCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)