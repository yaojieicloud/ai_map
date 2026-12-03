# CustomFileDataSourceFactoryTCanCreateDataSourceInWebClientCore Method

| CustomFileDataSourceFactoryTCanCreateDataSourceInWebClientCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to specify whether it should be possible to create the data source in the web client. The data source must be thread safe to support the web client.

            By default, custom data sources cannot be created in the web client. This prevents the user from creating analyses from the data source or use the data source to add data to an existing analysis.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomFileDataSourceFactoryT Class](T_Spotfire_Dxp_Application_Extension_CustomFileDataSourceFactory_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)