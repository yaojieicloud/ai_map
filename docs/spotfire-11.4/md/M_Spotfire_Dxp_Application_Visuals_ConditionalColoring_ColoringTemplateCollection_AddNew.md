# ColoringTemplateCollectionAddNew Method

| ColoringTemplateCollectionAddNew Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a new[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)and adds it to this collection.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Coloring AddNew( string preferredName )
```

##### Parameters
preferredNameType:SystemStringThe preferred display name. If this name is not unique withing

            the collection, the created color collection will have a name that is slightely modified.
##### Return Value
Type:[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)The newly added[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColoringTemplateCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)