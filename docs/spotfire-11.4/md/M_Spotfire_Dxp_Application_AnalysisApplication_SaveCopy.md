# AnalysisApplicationSaveCopy Method (LibraryItem, String, LibraryItemMetadataSettings, DocumentSaveSettings)

| AnalysisApplicationSaveCopy Method (LibraryItem, String, LibraryItemMetadataSettings, DocumentSaveSettings) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Saves a copy of the currently loaded document to the library 

            with the specified title in the specified folder.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public LibraryItem SaveCopy( LibraryItem folder, string title, LibraryItemMetadataSettings metadataSpecification, DocumentSaveSettings settings )
```

##### Parameters
folderType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library folder in which to save the document.titleType:SystemStringThe title of the library item that the document will be saved to.metadataSpecificationType:[Spotfire.Dxp.Framework.LibraryLibraryItemMetadataSettings](T_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings.md)The metadata to associate with the library item.settingsType:[Spotfire.Dxp.ApplicationDocumentSaveSettings](T_Spotfire_Dxp_Application_DocumentSaveSettings.md)Controls some aspects of how the document is saved. 

            For instance whether a configuration block is embedded.
##### Return Value
Type:[LibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)
## Remarks

---
Does not update DocumentOrigin et al.

            Will overwrite an existing item and keep the existing library item id (if permissions allow this).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)SaveCopy Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)