# QueryExecutor Delegate

| QueryExecutor Delegate | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
A delegate for executing query and returning a[DataReader](T_Spotfire_Dxp_Data_DataReader.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)