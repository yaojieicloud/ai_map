# AnalysisApplicationSaveAs Method (LibraryItem, String, LibraryItemMetadataSettings, DocumentSaveSettings)

| AnalysisApplicationSaveAs Method (LibraryItem, String, LibraryItemMetadataSettings, DocumentSaveSettings) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Saves the currently loaded document to the library

            with the specified title in the specified folder.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)SaveAs Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)