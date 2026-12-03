# ColoringTemplateCollectionAddCopy Method (Coloring, String)

| ColoringTemplateCollectionAddCopy Method (Coloring, String) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a copy of the given[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)with a new display name.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Coloring AddCopy( Coloring template, string preferredName )
```

##### Parameters
templateType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringColoring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)Template to copy.preferredNameType:SystemStringThe preferred display name that the copy should have.

            If this name is not unique withing the collection, the added[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)will have a name that is slightly modified.
##### Return Value
Type:[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)A copy of the provided template that has been inserted to this collection.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown iftemplateisnull. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColoringTemplateCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md)AddCopy Overload[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)