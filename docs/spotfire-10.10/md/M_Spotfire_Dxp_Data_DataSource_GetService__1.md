# DataSourceGetServiceT Method

| DataSourceGetServiceT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Convenience method to fetch a service for inheritors.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected T GetService<T>( IServiceProvider serviceProvider ) where T : class
```

##### Parameters
serviceProviderType:SystemIServiceProviderThe service provider.
##### Type Parameters
TThe type of the service to get.
##### Return Value
Type:TThe service implementation requested.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataSource Class](T_Spotfire_Dxp_Data_DataSource.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)