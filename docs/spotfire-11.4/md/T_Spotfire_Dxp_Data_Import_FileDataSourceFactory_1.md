# FileDataSourceFactoryT Class

| FileDataSourceFactoryT Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Template FileDataSourceFactory.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.ImportDataSourceFactory](T_Spotfire_Dxp_Data_Import_DataSourceFactory.md)[Spotfire.Dxp.Data.ImportFileDataSourceFactory](T_Spotfire_Dxp_Data_Import_FileDataSourceFactory.md)Spotfire.Dxp.Data.ImportFileDataSourceFactoryT[Spotfire.Dxp.Application.ExtensionCustomFileDataSourceFactoryT](T_Spotfire_Dxp_Application_Extension_CustomFileDataSourceFactory_1.md)Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract class FileDataSourceFactory<T> : FileDataSourceFactory where T : FileDataSource
```

##### Type Parameters
T
The FileDataSourceFactoryT type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)