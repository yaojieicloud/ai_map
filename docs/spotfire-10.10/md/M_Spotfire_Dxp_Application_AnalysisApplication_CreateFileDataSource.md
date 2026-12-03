# AnalysisApplicationCreateFileDataSource Method

| AnalysisApplicationCreateFileDataSource Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates the file data source from a path.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)