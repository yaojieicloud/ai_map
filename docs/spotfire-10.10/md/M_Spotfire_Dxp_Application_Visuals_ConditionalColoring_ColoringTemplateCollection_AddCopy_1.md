# ColoringTemplateCollectionAddCopy Method (Coloring, String)

| ColoringTemplateCollectionAddCopy Method (Coloring, String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a copy of the given[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)with a new display name.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Coloring AddCopy( Coloring template, string preferredName )
```

##### Parameters
templateType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringColoring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)Template to copy.preferredNameType:SystemStringThe preferred display name that the copy should have.

            If this name is not unique withing the collection, the added[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)will have a name that is slightely modified.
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColoringTemplateCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md)AddCopy Overload[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)