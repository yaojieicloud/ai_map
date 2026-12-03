# ColoringSaveAs Method (LibraryItem, String, IEnumerableString)

| ColoringSaveAs Method (LibraryItem, String, IEnumerableString) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Saves the coloring as a new item in the library.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public LibraryItem SaveAs( LibraryItem folder, string title, IEnumerable<string> keywords )
```

##### Parameters
folderType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library folder in which to save the coloring to.titleType:SystemStringThe title of the library item.keywordsType:System.Collections.GenericIEnumerableStringThe keywords.
##### Return Value
Type:[LibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The new library item.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [CanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_CanceledException.md) | If the user cancelled the operation. |
| ArgumentNullException | Iffolderis null. |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | Thrown if it was not possible to store the coloring in the library. |

## Remarks

---
This method will overwrite any existing item but keep the existing library item id.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Coloring Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)SaveAs Overload[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)[ColoringTemplateCollectionAddFromLibrary(LibraryItem)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_AddFromLibrary.md)