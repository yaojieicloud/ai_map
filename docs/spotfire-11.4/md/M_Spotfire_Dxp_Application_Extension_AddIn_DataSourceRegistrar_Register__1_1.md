# AddInDataSourceRegistrarRegisterT Method (CustomTypeIdentifier)

| AddInDataSourceRegistrarRegisterT Method (CustomTypeIdentifier) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a new data source.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Register<T>( CustomTypeIdentifier typeId ) where T : new(), CustomDataSource
```

##### Parameters
typeIdType:[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)The data source type identifier.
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