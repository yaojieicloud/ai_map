# QueryExecutor Delegate

| QueryExecutor Delegate | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
A delegate for executing query and returning a[DataReader](T_Spotfire_Dxp_Data_DataReader.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)