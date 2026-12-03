# AnalysisApplicationOpen Method (String, DocumentOpenSettings)

| AnalysisApplicationOpen Method (String, DocumentOpenSettings) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Opens an analysis from the specified file, using the best 

            matching reader.

            Any currently open document will be closed.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract bool Open( string filePath, DocumentOpenSettings settings )
```

##### Parameters
filePathType:SystemStringThe path to the file to open.settingsType:[Spotfire.Dxp.ApplicationDocumentOpenSettings](T_Spotfire_Dxp_Application_DocumentOpenSettings.md)Controls how the document is opened. For instance whether the 

            document is auto configured.
##### Return Value
Type:BooleanThis method always returns true. If there is an error during loading or if the user

            cancels a prompt, an exception is thrown.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [ImportException](T_Spotfire_Dxp_Data_Exceptions_ImportException.md) | If the import fails, for example the data reader is not able to provide the data to import. |
| [CanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_CanceledException.md) | If the opening of the file is canceled by the user. |
| NotSupportedException | This method is called in the Spotfire Web Player. |

## Remarks

---
The operation is executed with progress information.
Any modifications of the document specified by the settings, for instance AutoConfigure and ConfigurationBlockText are performed before the undo/redo framework is enabled.

This method is not supported in the Spotfire Web Player. Calling it there will cause a NotSupportedException to be thrown.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)Open Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)