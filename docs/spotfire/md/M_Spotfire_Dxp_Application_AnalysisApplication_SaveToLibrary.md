# AnalysisApplicationSaveToLibrary Method (Guid, DocumentSaveSettings)

| AnalysisApplicationSaveToLibrary Method (Guid, DocumentSaveSettings) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Saves the current document in the Spotfire Server Library

            and overwrites an existing document. This operation can only be 

            used to overwrite an already existing document in the library.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Save() or SaveAs(LibraryItem, ...) instead.")] public virtual bool SaveToLibrary( Guid entryId, DocumentSaveSettings settings )
```

##### Parameters
entryIdType:SystemGuidThe unique id of the entry to overwrite.settingsType:[Spotfire.Dxp.ApplicationDocumentSaveSettings](T_Spotfire_Dxp_Application_DocumentSaveSettings.md)Controls some aspects of how the document is saved. 

            For instance whether a configuration block is embedded.
##### Return Value
Type:Booleantrueif the document was successfully saved.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | this method is not called from the application main thread or if no document is loaded in the application. |
| ArgumentNullException | settingsisnull. |
| ArgumentException | entryIdis an empty GUID or no entry with this value exists in the library. |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | if a communication error occurs when saving the document in the Library. |
| NotSupportedException | This method is called in the Spotfire Web Player. |

## Remarks

---
This operation is not executed with progress, that is, no progress

            dialog is shown while the current document is being uploaded and

            saved in the library.
This method is not supported in the Spotfire Web Player. Calling it there will cause a NotSupportedException to be thrown.

## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)SaveToLibrary Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)