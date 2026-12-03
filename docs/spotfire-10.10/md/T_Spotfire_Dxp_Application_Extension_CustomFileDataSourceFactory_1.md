# CustomFileDataSourceFactoryT Class

| CustomFileDataSourceFactoryT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for factories that create a[CustomFileDataSource](T_Spotfire_Dxp_Application_Extension_CustomFileDataSource.md).

            data source.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.ImportDataSourceFactory](T_Spotfire_Dxp_Data_Import_DataSourceFactory.md)[Spotfire.Dxp.Data.ImportFileDataSourceFactory](T_Spotfire_Dxp_Data_Import_FileDataSourceFactory.md)[Spotfire.Dxp.Data.ImportFileDataSourceFactory](T_Spotfire_Dxp_Data_Import_FileDataSourceFactory_1.md)TSpotfire.Dxp.Application.ExtensionCustomFileDataSourceFactoryTNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class CustomFileDataSourceFactory<T> : FileDataSourceFactory<T> where T : CustomFileDataSource
```

##### Type Parameters
T
The CustomFileDataSourceFactoryT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomFileDataSourceFactoryT(CustomTypeIdentifier)](M_Spotfire_Dxp_Application_Extension_CustomFileDataSourceFactory_1__ctor.md) | Initializes a new instance of the CustomFileDataSourceFactoryT class. |
|   | [CustomFileDataSourceFactoryT(CustomTypeIdentifier, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_CustomFileDataSourceFactory_1__ctor_1.md) | Initializes a new instance of the CustomDataSource class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddSupportedFileExtensionsCore](M_Spotfire_Dxp_Application_Extension_CustomFileDataSourceFactory_1_AddSupportedFileExtensionsCore.md) | Override this method to add the supported file extensions. |
|   | [CanCreateDataSourceInWebClientCore](M_Spotfire_Dxp_Application_Extension_CustomFileDataSourceFactory_1_CanCreateDataSourceInWebClientCore.md) | Override this method to specify whether it should be possible to create the data source in the web client. The data source must be thread safe to support the web client. By default, custom data sources cannot be created in the web client. This prevents the user from creating analyses from the data source or use the data source to add data to an existing analysis. |
|   | [CreateCore](M_Spotfire_Dxp_Application_Extension_CustomFileDataSourceFactory_1_CreateCore.md) | Override this method to create the custom file data source. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetFileFormatMatchCore](M_Spotfire_Dxp_Data_Import_FileDataSourceFactory_GetFileFormatMatchCore.md) | Override this method to return the file format match.(Inherited from[FileDataSourceFactory](T_Spotfire_Dxp_Data_Import_FileDataSourceFactory.md).) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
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