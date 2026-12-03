# AddInRegisterDataSources Method

| AddInRegisterDataSources Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to extend the application with new data sources.

            For each new type of data source, a[DataSourceFactory](T_Spotfire_Dxp_Data_Import_DataSourceFactory.md)is registered

            with the[AddInDataSourceRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataSourceRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void RegisterDataSources( AddInDataSourceRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInDataSourceRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataSourceRegistrar.md)Object responsible for registering new data sources.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)