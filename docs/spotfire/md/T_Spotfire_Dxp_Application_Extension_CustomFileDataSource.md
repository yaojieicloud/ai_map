# CustomFileDataSource Class

| CustomFileDataSource Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for custom file data sources. Extend this class to implement a custom

            file data source.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)[Spotfire.Dxp.Data.ImportFileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md)Spotfire.Dxp.Application.ExtensionCustomFileDataSourceNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public abstract class CustomFileDataSource : FileDataSource
```

The CustomFileDataSource type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomFileDataSource](M_Spotfire_Dxp_Application_Extension_CustomFileDataSource__ctor.md) | Initializes a new instance of the CustomFileDataSource class. |
|   | [CustomFileDataSource(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Application_Extension_CustomFileDataSource__ctor_1.md) | Implements ISerializable. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AlwaysLoadOnApplicationThread](P_Spotfire_Dxp_Application_Extension_CustomFileDataSource_AlwaysLoadOnApplicationThread.md) | Gets a value indicating whether this data source always should be loaded on the application thread. The default value is false. |
|   | [DataOriginIsStream](P_Spotfire_Dxp_Data_Import_FileDataSource_DataOriginIsStream.md) | Gets a value indicating whether the data origin is a stream.(Inherited from[FileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md).) |
|   | [FilePath](P_Spotfire_Dxp_Data_Import_FileDataSource_FilePath.md) | Gets or sets the file path.(Inherited from[FileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md).) |
|   | [IsLinkable](P_Spotfire_Dxp_Data_Import_FileDataSource_IsLinkable.md) | Gets a value indicating whether this instance supports linked data mode.(Inherited from[FileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md).) |
|   | [IsPromptingAllowed](P_Spotfire_Dxp_Data_DataSource_IsPromptingAllowed.md) | Gets or sets a value indicating whether prompting is allowed is allowed for this data source instance.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataSource_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataSource_Name.md) | Gets the display name of the data source. Same as the document title by default.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [ReuseSettingsWithoutPrompting](P_Spotfire_Dxp_Data_DataSource_ReuseSettingsWithoutPrompting.md) | Gets or sets a value indicating whether settings should be reused without prompting or not. Determines if the data source should be opened in silent mode, prompting the user only when necessary, or if the user should get a chance to modify the settings even if they are valid.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [TypeId](P_Spotfire_Dxp_Data_DataSource_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Connect](M_Spotfire_Dxp_Data_DataSource_Connect.md) | Creates a DataSourceConnection, using the specified serviceProvider and the settings in this data source instance. If needed, and allowed by the current prompt mode, the user may be prompted for additional settings.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [ConnectCore](M_Spotfire_Dxp_Data_DataSource_ConnectCore.md) | Creates a DataSourceConnection, using the specified serviceProvider and the settings in this data source instance. If needed, and allowed by the current prompt mode, the user may be prompted for additional settings.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [ConnectWithDelayedPrompting](M_Spotfire_Dxp_Data_DataSource_ConnectWithDelayedPrompting.md) | Creates a DataSourceConnection, using the specified serviceProvider and the settings in this data source instance. If needed, and allowed by the current prompt mode, the user may be prompted for additional settings.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GenerateDataHistoryCore](M_Spotfire_Dxp_Data_Import_FileDataSource_GenerateDataHistoryCore.md) | Create detail information for the DataSource. See DataHistoryBuilder for more information on how to add detailed information to the data history.(Inherited from[FileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md).) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Import_FileDataSource_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object.(Inherited from[FileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md).) |
|   | [GetServiceT](M_Spotfire_Dxp_Data_DataSource_GetService__1.md) | Convenience method to fetch a service for inheritors.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OpenFileStream](M_Spotfire_Dxp_Data_Import_FileDataSource_OpenFileStream.md) | Creates a new file stream to be used for a new reader.(Inherited from[FileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md).) |
|   | [SupportsWebPromptingCore](M_Spotfire_Dxp_Data_DataSource_SupportsWebPromptingCore.md) | Override this method to indicate whether the data source supports prompting using a web UI.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)