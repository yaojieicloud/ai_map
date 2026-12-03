# DataSourceConnectionExecuteQuery2 Method

| DataSourceConnectionExecuteQuery2 Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Executes the query with the current data source settings and returns the resulting[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataSourceConnection Class](T_Spotfire_Dxp_Data_DataSourceConnection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)