# DataSourceConnectionExecuteQuery2 Method

| DataSourceConnectionExecuteQuery2 Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Executes the query with the current data source settings and returns the resulting[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataRowReader ExecuteQuery2()
```

##### Return Value
Type:[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)A new[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)instance.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [ImportException](T_Spotfire_Dxp_Data_Exceptions_ImportException.md) | Failed to execute data source query. |

## Remarks

---
The caller is responsible to dispose the returned data reader.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataSourceConnection Class](T_Spotfire_Dxp_Data_DataSourceConnection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)