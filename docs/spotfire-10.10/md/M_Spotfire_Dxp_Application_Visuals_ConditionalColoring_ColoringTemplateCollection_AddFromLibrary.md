# ColoringTemplateCollectionAddFromLibrary Method

| ColoringTemplateCollectionAddFromLibrary Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds the specified color scheme from the library to this[ColoringTemplateCollection](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md).Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Coloring AddFromLibrary( LibraryItem colorLibraryItem )
```

##### Parameters
colorLibraryItemType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library item for the[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)to get.
##### Return Value
Type:[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)The added[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | If it was impossible to open the Coloring, i.e. if the server was offline. |
| [CanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_CanceledException.md) | If the user cancels the operation. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColoringTemplateCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)