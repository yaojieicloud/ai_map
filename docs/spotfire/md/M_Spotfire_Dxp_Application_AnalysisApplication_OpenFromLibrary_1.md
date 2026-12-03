# AnalysisApplicationOpenFromLibrary Method (String, String)

| AnalysisApplicationOpenFromLibrary Method (String, String) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Opens a file from the Spotfire Server library with a 

            known name located at a known path.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Open(LibraryItem, DocumentOpenSettings) instead.")] public bool OpenFromLibrary( string path, string name )
```

##### Parameters
pathType:SystemStringThe path of the directory in which the entry to open is located.nameType:SystemStringThe name of the library entry to open.
##### Return Value
Type:Booleantrueif the document was loaded; otherwisefalse.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NotSupportedException | This method is called in the Spotfire Web Player. |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | no matching saved library entry with the given path and name is found.<br>-or-<br>the given document is not a valid Spotfire analysis file.<br>-or-<br>the file contains linked data to import, but the import fails.<br>-or-<br>a communication error occurs when reading the document from the Library. |
| [CanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_CanceledException.md) | If the opening of the file is canceled by the user. |
| InvalidOperationException | This method is not called from the application main thread. |
| ArgumentNullException | One of the arguments are null. |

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
string path="/DXP Files/Sales"; string name="Sales February"; bool loaded = application.OpenFromLibrary(path, name);
```
To execute with progress and prompts:
```csharp
string path="/DXP Files/Sales"; string name="Sales February"; ProgressService progressService = application.GetService<ProgressService>(); progressService.ExecuteWithProgress("Opening from Library", "Opening " + name, delegate() { bool loaded = application.OpenFromLibrary(path, name); });
```

## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)OpenFromLibrary Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)