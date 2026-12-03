# AnalysisApplicationSaveToLibrary Method (Guid, DocumentSaveSettings)

| AnalysisApplicationSaveToLibrary Method (Guid, DocumentSaveSettings) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Saves the current document in the TIBCO Spotfire Server Library

            and overwrites an existing document. This operation can only be 

            used to overwrite an already existing document in the library.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)SaveToLibrary Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)