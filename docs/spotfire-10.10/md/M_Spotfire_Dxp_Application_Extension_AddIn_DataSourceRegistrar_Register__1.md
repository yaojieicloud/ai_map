# AddInDataSourceRegistrarRegisterT Method (CustomFileDataSourceFactoryT)

| AddInDataSourceRegistrarRegisterT Method (CustomFileDataSourceFactoryT) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Registers a new file data source factory.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddInDataSourceRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_DataSourceRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)