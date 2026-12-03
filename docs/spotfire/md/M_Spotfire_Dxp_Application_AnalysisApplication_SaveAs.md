# AnalysisApplicationSaveAs Method (LibraryItem, String, LibraryItemMetadataSettings, DocumentSaveSettings)

| AnalysisApplicationSaveAs Method (LibraryItem, String, LibraryItemMetadataSettings, DocumentSaveSettings) | Spotfire 15.1 API Reference |
| --- | --- |
Saves the currently loaded document to the library

            with the specified title in the specified folder.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public LibraryItem SaveAs( LibraryItem folder, string title, LibraryItemMetadataSettings metadataSettings, DocumentSaveSettings settings )
```

##### Parameters
folderType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library folder in which to save the document.titleType:SystemStringThe title of the library item that the document will be saved to.metadataSettingsType:[Spotfire.Dxp.Framework.LibraryLibraryItemMetadataSettings](T_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings.md)The metadata to associate with the library item.settingsType:[Spotfire.Dxp.ApplicationDocumentSaveSettings](T_Spotfire_Dxp_Application_DocumentSaveSettings.md)Controls some aspects of how the document is saved. 

            For instance whether a configuration block is embedded.
##### Return Value
Type:[LibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | If there are any issues in accessing the library. |

## Remarks

---
This method will overwrite an existing item but keep the existing library item id.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)SaveAs Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)