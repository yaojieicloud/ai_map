# AddInDataSourceRegistrar Class

| AddInDataSourceRegistrar Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class is used when overriding the[RegisterDataSources(AddInDataSourceRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataSources.md)method

            to register new data sources.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInDataSourceRegistrarNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class DataSourceRegistrar
```

The AddInDataSourceRegistrar type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [RegisterT(CustomFileDataSourceFactoryT)](M_Spotfire_Dxp_Application_Extension_AddIn_DataSourceRegistrar_Register__1.md) | Registers a new file data source factory. |
|   | [RegisterT(CustomTypeIdentifier)](M_Spotfire_Dxp_Application_Extension_AddIn_DataSourceRegistrar_Register__1_1.md) | Registers a new data source. |
|   | [RegisterT(CustomTypeIdentifier, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_AddIn_DataSourceRegistrar_Register__1_2.md) | Registers a new data source. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)