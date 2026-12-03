# AnalysisApplicationSave Method

| AnalysisApplicationSave Method | Spotfire 15.1 API Reference |
| --- | --- |
Saves the current loaded document to its last save location.

            This is not possible if the loaded document was not an analysis file

            loaded from a file path or from the library.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)Save Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)