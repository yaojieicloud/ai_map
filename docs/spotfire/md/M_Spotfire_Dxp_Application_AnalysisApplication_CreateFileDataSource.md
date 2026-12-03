# AnalysisApplicationCreateFileDataSource Method

| AnalysisApplicationCreateFileDataSource Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates the file data source from a path.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataSource CreateFileDataSource( string filePath )
```

##### Parameters
filePathType:SystemStringThe path of the file from which to read data.
##### Return Value
Type:[DataSource](T_Spotfire_Dxp_Data_DataSource.md)A data source.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If the file pointed out byfilePathcannot be read by any data source currently defined in the application. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)