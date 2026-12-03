# ColoringCollectionAddCopy Method

| ColoringCollectionAddCopy Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a copy of the given color rule collection with a new display name.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Coloring AddCopy( Coloring coloring )
```

##### Parameters
coloringType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringColoring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)The coloring to copy.
##### Return Value
Type:[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)A copy of the provided coloring that has been inserted to this collection.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifcoloringisnull. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColoringCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)