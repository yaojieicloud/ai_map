# AnalysisApplicationOpen Method (DataSource)

| AnalysisApplicationOpen Method (DataSource) | Spotfire 15.1 API Reference |
| --- | --- |
Opens a new document with data loaded from the specified source.

            Any currently open document will be closed.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Open( DataSource source )
```

##### Parameters
sourceType:[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)The data source from which data is to be opened.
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
When a document is opened using a call to this method, the document will not be auto configured. This means that: no default visual page is addedno default visualization is createdthe user preferences (for example whether or not to show the cover page, the page visualization mode, the filter panel mode, etc.) are not be appliedthe filter panel is not configured, that is, no filters are added. All of these operations must be performed explicitly through calls to AutoConfigure, ApplyUserPreferences, and AutoConfigure, respectively.

This method is not supported in the Spotfire Web Player. Calling it there will cause a NotSupportedException to be thrown.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)Open Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)