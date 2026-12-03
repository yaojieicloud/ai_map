# CustomFileDataSourceFactoryTCanCreateDataSourceInWebClientCore Method

| CustomFileDataSourceFactoryTCanCreateDataSourceInWebClientCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to specify whether it should be possible to create the data source in the web client. The data source must be thread safe to support the web client.

            By default, custom data sources cannot be created in the web client. This prevents the user from creating analyses from the data source or use the data source to add data to an existing analysis.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual bool CanCreateDataSourceInWebClientCore()
```

##### Return Value
Type:Booleantrue, if it should be possible to create the data source in the web client.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomFileDataSourceFactoryT Class](T_Spotfire_Dxp_Application_Extension_CustomFileDataSourceFactory_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)