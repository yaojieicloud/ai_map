# AnalysisApplicationSave Method

| AnalysisApplicationSave Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Saves the current loaded document to its last save location.

            This is not possible if the loaded document was not an analysis file

            loaded from a file path or from the library.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Save()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If no document is opened<br>-or-<br>If the document was not previously saved. |
| IOException | If there are any issues in accessing the file. |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | If there are any issues in accessing the library. |
| [CanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_CanceledException.md) | If the saving of the document is canceled by the user. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)Save Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)