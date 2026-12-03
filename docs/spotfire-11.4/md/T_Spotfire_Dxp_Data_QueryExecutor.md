# QueryExecutor Delegate

| QueryExecutor Delegate | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
A delegate for executing query and returning a[DataReader](T_Spotfire_Dxp_Data_DataReader.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Spotfire.Dxp.Data.QueryExecutor2 instead.")] public delegate DataReader QueryExecutor( IServiceProvider serviceProvider )
```

##### Parameters
serviceProviderType:SystemIServiceProviderThe service provider.
##### Return Value
Type:[DataReader](T_Spotfire_Dxp_Data_DataReader.md)A[DataReader](T_Spotfire_Dxp_Data_DataReader.md)instance.
## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)