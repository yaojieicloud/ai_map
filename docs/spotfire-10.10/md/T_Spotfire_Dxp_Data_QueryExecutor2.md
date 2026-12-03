# QueryExecutor2 Delegate

| QueryExecutor2 Delegate | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A delegate for executing query and returning a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public delegate DataRowReader QueryExecutor2( IServiceProvider serviceProvider )
```

##### Parameters
serviceProviderType:SystemIServiceProviderThe service provider
##### Return Value
Type:[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)The[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).
## Remarks

---
This delegate is used in the[CreateConnection2(DataSource, QueryExecutor2, IServiceProvider)](M_Spotfire_Dxp_Data_DataSourceConnection_CreateConnection2.md)and[CreateConnection2(DataSource, QueryExecutor2, IServiceProvider, IEnumerableObject)](M_Spotfire_Dxp_Data_DataSourceConnection_CreateConnection2_1.md)methods.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)