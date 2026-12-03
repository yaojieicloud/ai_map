# DataSourceGetServiceT Method

| DataSourceGetServiceT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Convenience method to fetch a service for inheritors.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataSource Class](T_Spotfire_Dxp_Data_DataSource.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)