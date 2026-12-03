# AddInRegisterDataSources Method

| AddInRegisterDataSources Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to extend the application with new data sources.

            For each new type of data source, a[DataSourceFactory](T_Spotfire_Dxp_Data_Import_DataSourceFactory.md)is registered

            with the[AddInDataSourceRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataSourceRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)