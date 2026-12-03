# AddInDataSourceRegistrarRegisterT Method (CustomFileDataSourceFactoryT)

| AddInDataSourceRegistrarRegisterT Method (CustomFileDataSourceFactoryT) | Spotfire 15.1 API Reference |
| --- | --- |
Registers a new file data source factory.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Register<T>( CustomFileDataSourceFactory<T> factory ) where T : CustomFileDataSource
```

##### Parameters
factoryType:[Spotfire.Dxp.Application.ExtensionCustomFileDataSourceFactory](T_Spotfire_Dxp_Application_Extension_CustomFileDataSourceFactory_1.md)TA data file source factory.
##### Type Parameters
T
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddInDataSourceRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_DataSourceRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)