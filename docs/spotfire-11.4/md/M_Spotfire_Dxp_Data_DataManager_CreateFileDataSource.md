# DataManagerCreateFileDataSource Method

| DataManagerCreateFileDataSource Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates the file data source from a path.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataManager Class](T_Spotfire_Dxp_Data_DataManager.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)