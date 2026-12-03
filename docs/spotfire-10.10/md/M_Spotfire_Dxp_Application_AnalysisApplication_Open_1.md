# AnalysisApplicationOpen Method (DataSource, DocumentOpenSettings)

| AnalysisApplicationOpen Method (DataSource, DocumentOpenSettings) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Opens a new document with data loaded from the specified source.

            Any currently open document will be closed.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public virtual bool Open( DataSource source, DocumentOpenSettings settings )
```

##### Parameters
sourceType:[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)The data source from which data is to be opened.settingsType:[Spotfire.Dxp.ApplicationDocumentOpenSettings](T_Spotfire_Dxp_Application_DocumentOpenSettings.md)Controls how the document is opened. For instance whether the 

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
This method is not supported in the Spotfire Web Player. Calling it there will cause aNotSupportedExceptionto be thrown.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)Open Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)