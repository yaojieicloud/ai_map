# AddInDataSourceRegistrarRegisterT Method (CustomFileDataSourceFactoryT)

| AddInDataSourceRegistrarRegisterT Method (CustomFileDataSourceFactoryT) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a new file data source factory.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInDataSourceRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_DataSourceRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)