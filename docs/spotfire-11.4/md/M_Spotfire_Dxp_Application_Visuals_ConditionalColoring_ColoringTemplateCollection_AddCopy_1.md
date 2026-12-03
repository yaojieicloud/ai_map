# ColoringTemplateCollectionAddCopy Method (Coloring, String)

| ColoringTemplateCollectionAddCopy Method (Coloring, String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a copy of the given[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)with a new display name.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColoringTemplateCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md)AddCopy Overload[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)