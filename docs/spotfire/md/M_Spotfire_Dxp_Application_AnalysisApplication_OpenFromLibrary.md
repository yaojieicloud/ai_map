# AnalysisApplicationOpenFromLibrary Method (Guid, DocumentOpenSettings)

| AnalysisApplicationOpenFromLibrary Method (Guid, DocumentOpenSettings) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Opens a library entry given the unique id (GUID) of that entry.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Open(LibraryItem, DocumentOpenSettings) instead.")] public virtual bool OpenFromLibrary( Guid entryId, DocumentOpenSettings settings )
```

##### Parameters
entryIdType:SystemGuidThe id of the entry to load in Spotfire.settingsType:[Spotfire.Dxp.ApplicationDocumentOpenSettings](T_Spotfire_Dxp_Application_DocumentOpenSettings.md)Controls how the document is opened. For instance whether the 

             document is auto configured.
##### Return Value
Type:Booleantrueif the document was loaded; otherwisefalse.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | This method is not called from the application main thread. |
| [CanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_CanceledException.md) | If the opening of the file is canceled by the user. |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | no matching saved library entry with the given id exists.<br>-or-<br>the given document is not a valid Spotfire analysis file.<br>-or-<br>the file contains linked data to import, but the import fails.<br>-or-<br>a communication occurs when saving the document in the Library.<br> |
| NotSupportedException | This method is called in the Spotfire Web Player. |

## Remarks

---
This operation by default is not executed with progress, that is, no progress

             dialog is shown while the current document is being read from 

             the library. Note that if the document in the library requires any prompting

             the prompts will be suppressed unless this operation is executed with progress.
This method is not supported in the Spotfire Web Player. Calling it there will cause a NotSupportedException to be thrown.

## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)OpenFromLibrary Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)