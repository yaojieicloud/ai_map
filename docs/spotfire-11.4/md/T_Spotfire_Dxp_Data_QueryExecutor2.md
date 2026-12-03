# QueryExecutor2 Delegate

| QueryExecutor2 Delegate | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
A delegate for executing query and returning a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)