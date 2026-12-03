# CustomDataSourceAlwaysLoadOnApplicationThread Property

| CustomDataSourceAlwaysLoadOnApplicationThread Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a value indicating whether this data source always should be loaded on

            the application thread. The default value isfalse.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual bool AlwaysLoadOnApplicationThread { get; }
```

##### Property Value
Type:Boolean
## Remarks

---
Setting this to true means that data from this data source cannot be loaded or added in parallel. This might

            increase the time it takes to open a dxp-file with this data. Only set AlwaysLoadOnApplicationThread to true as a last

            resort if you are certain that your data source must be connected to on the application thread, or its reader must

            be executed on the application thread. Consider rewriting the data source to avoid having to set AlwaysLoadOnApplicationThread

            to true. Note that a data source should under no circumstance use any part of the document. Such use is unsupported,

            fragile and prone to bugs related to dependencies, concurrency and more.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[CustomDataSource Class](T_Spotfire_Dxp_Application_Extension_CustomDataSource.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)