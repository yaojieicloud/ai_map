# ColoringCollectionRemoveMapping Method

| ColoringCollectionRemoveMapping Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the mapping between the specified[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)instance and the specified[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)value.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool RemoveMapping( CategoryKey category )
```

##### Parameters
categoryType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)The category to remove the mapping for.
##### Return Value
Type:Booleantrueif the mapping is successfully removed, otherwisefalse.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifcategoryisnull. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColoringCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)