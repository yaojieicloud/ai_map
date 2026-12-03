# ColoringTemplateCollectionAddFromLibrary Method

| ColoringTemplateCollectionAddFromLibrary Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds the specified color scheme from the library to this[ColoringTemplateCollection](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md).Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColoringTemplateCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)