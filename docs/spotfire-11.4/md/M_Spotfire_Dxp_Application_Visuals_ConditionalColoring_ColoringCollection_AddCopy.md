# ColoringCollectionAddCopy Method

| ColoringCollectionAddCopy Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a copy of the given color rule collection with a new display name.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColoringCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)