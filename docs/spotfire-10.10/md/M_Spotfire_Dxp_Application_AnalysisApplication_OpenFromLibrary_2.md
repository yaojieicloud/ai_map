# AnalysisApplicationOpenFromLibrary Method (String, String, DocumentOpenSettings)

| AnalysisApplicationOpenFromLibrary Method (String, String, DocumentOpenSettings) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Opens a file from the TIBCO Spotfire Server library with a 

            known name located at a known path.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Open(LibraryItem, DocumentOpenSettings) instead.")] public virtual bool OpenFromLibrary( string path, string name, DocumentOpenSettings settings )
```

##### Parameters
pathType:SystemStringThe path of the directory in which the entry to open is located.nameType:SystemStringThe name of the library entry to open.settingsType:[Spotfire.Dxp.ApplicationDocumentOpenSettings](T_Spotfire_Dxp_Application_DocumentOpenSettings.md)Controls how the document is opened.
##### Return Value
Type:Booleantrueif the document was loaded; otherwisefalse.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | no matching saved library entry with the given path and name is found.<br>-or-<br>the given document is not a valid TIBCO Spotfire analysis file.<br>-or-<br>the file contains linked data to import, but the import fails.<br>-or-<br>a communication error occurs when reading the document from the Library. |
| InvalidOperationException | This method is not called from the application main thread. |
| [CanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_CanceledException.md) | If the opening of the file is canceled by the user. |
| ArgumentNullException | One of the arguments are null. |
| NotSupportedException | This method is called in the Spotfire Web Player. |

## Remarks

---
This operation by default is not executed with progress, that is, no progress

            dialog is shown while the current document is being read from 

            the library. Note that if the document in the library requires any prompting

            the prompts will be suppressed unless this operation is executed with progress.
This method is not supported in the Spotfire Web Player. Calling it there will cause a NotSupportedException to be thrown.

## Examples

---
To execute without progress:
```csharp
string path="/DXP Files/Sales"; string name="Sales February"; DocumentOpenSettings settings = new DocumentOpenSettings() bool loaded = application.OpenFromLibrary(path, name, settings);
```
To execute with progress and prompts:
```csharp
string path="/DXP Files/Sales"; string name="Sales February"; DocumentOpenSettings settings = new DocumentOpenSettings() ProgressService progressService = application.GetService<ProgressService>(); progressService.ExecuteWithProgress("Opening from Library", "Opening " + name, delegate() { bool loaded = application.OpenFromLibrary(path, name, settings); });
```

## Version Information

---

##### 
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)OpenFromLibrary Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)