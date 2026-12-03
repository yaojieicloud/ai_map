# DataSourceConnectionExecuteQuery2 Method

| DataSourceConnectionExecuteQuery2 Method | Spotfire 15.1 API Reference |
| --- | --- |
Executes the query with the current data source settings and returns the resulting[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataSourceConnection Class](T_Spotfire_Dxp_Data_DataSourceConnection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)