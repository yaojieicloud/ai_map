# FileDataSource Class

| FileDataSource Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Abstract base class for file data sources.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)Spotfire.Dxp.Data.ImportFileDataSource[Spotfire.Dxp.Application.ExtensionCustomFileDataSource](T_Spotfire_Dxp_Application_Extension_CustomFileDataSource.md)[Spotfire.Dxp.Data.ImportSbdfFileDataSource](T_Spotfire_Dxp_Data_Import_SbdfFileDataSource.md)[Spotfire.Dxp.Data.ImportStdfFileDataSource](T_Spotfire_Dxp_Data_Import_StdfFileDataSource.md)[Spotfire.Dxp.Data.ImportTextFileDataSource](T_Spotfire_Dxp_Data_Import_TextFileDataSource.md)Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(31, 0)] public abstract class FileDataSource : DataSource
```

The FileDataSource type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [FileDataSource](M_Spotfire_Dxp_Data_Import_FileDataSource__ctor.md) | Initializes a new instance of the FileDataSource class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataOriginIsStream](P_Spotfire_Dxp_Data_Import_FileDataSource_DataOriginIsStream.md) | Gets a value indicating whether the data origin is a stream. |
|   | [FilePath](P_Spotfire_Dxp_Data_Import_FileDataSource_FilePath.md) | Gets or sets the file path. |
|   | [IsLinkable](P_Spotfire_Dxp_Data_Import_FileDataSource_IsLinkable.md) | Gets a value indicating whether this instance supports linked data mode.(Overrides[DataSourceIsLinkable](P_Spotfire_Dxp_Data_DataSource_IsLinkable.md).) |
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
|   | [CreateTempFile](M_Spotfire_Dxp_Data_Import_FileDataSource_CreateTempFile.md) | Creates a temp file from the given stream. The file is stored in a dedicated temp directory, and is automatically deleted at a scheduled time. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GenerateDataHistoryCore](M_Spotfire_Dxp_Data_Import_FileDataSource_GenerateDataHistoryCore.md) | Create detail information for the DataSource. See DataHistoryBuilder for more information on how to add detailed information to the data history.(Overrides[DataSourceGenerateDataHistoryCore(DataHistoryBuilder)](M_Spotfire_Dxp_Data_DataSource_GenerateDataHistoryCore.md).) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Import_FileDataSource_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object.(Overrides[DataSourceGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Data_DataSource_GetObjectData.md).) |
|   | [GetServiceT](M_Spotfire_Dxp_Data_DataSource_GetService__1.md) | Convenience method to fetch a service for inheritors.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OpenFileStream](M_Spotfire_Dxp_Data_Import_FileDataSource_OpenFileStream.md) | Creates a new file stream to be used for a new reader. |
|   | [SupportsWebPromptingCore](M_Spotfire_Dxp_Data_DataSource_SupportsWebPromptingCore.md) | Override this method to indicate whether the data source supports prompting using a web UI.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)