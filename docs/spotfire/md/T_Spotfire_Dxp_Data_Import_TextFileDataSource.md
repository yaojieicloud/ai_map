# TextFileDataSource Class

| TextFileDataSource Class | Spotfire 15.1 API Reference |
| --- | --- |
Data Source for delimited text files. Used when loading and saving linked data.

            Provides handle to aTextDataReaderfor text data retrieval.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)[Spotfire.Dxp.Data.ImportFileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md)Spotfire.Dxp.Data.ImportTextFileDataSourceNamespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public sealed class TextFileDataSource : FileDataSource
```

The TextFileDataSource type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [TextFileDataSource(Stream)](M_Spotfire_Dxp_Data_Import_TextFileDataSource__ctor.md) | Initializes a new instance of the TextFileDataSource class. |
|   | [TextFileDataSource(Stream, TextDataReaderSettings)](M_Spotfire_Dxp_Data_Import_TextFileDataSource__ctor_1.md) | Initializes a new instance of the TextFileDataSource class. |
|   | [TextFileDataSource(String, TextDataReaderSettings)](M_Spotfire_Dxp_Data_Import_TextFileDataSource__ctor_2.md) | Initializes a new instance of the TextFileDataSource class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataOriginIsStream](P_Spotfire_Dxp_Data_Import_FileDataSource_DataOriginIsStream.md) | Gets a value indicating whether the data origin is a stream.(Inherited from[FileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md).) |
|   | [FilePath](P_Spotfire_Dxp_Data_Import_FileDataSource_FilePath.md) | Gets or sets the file path.(Inherited from[FileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md).) |
|   | [IsLinkable](P_Spotfire_Dxp_Data_Import_FileDataSource_IsLinkable.md) | Gets a value indicating whether this instance supports linked data mode.(Inherited from[FileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md).) |
|   | [IsPromptingAllowed](P_Spotfire_Dxp_Data_DataSource_IsPromptingAllowed.md) | Gets or sets a value indicating whether prompting is allowed is allowed for this data source instance.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataSource_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataSource_Name.md) | Gets the display name of the data source. Same as the document title by default.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [ReuseSettingsWithoutPrompting](P_Spotfire_Dxp_Data_DataSource_ReuseSettingsWithoutPrompting.md) | Gets or sets a value indicating whether settings should be reused without prompting or not. Determines if the data source should be opened in silent mode, prompting the user only when necessary, or if the user should get a chance to modify the settings even if they are valid.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [Settings](P_Spotfire_Dxp_Data_Import_TextFileDataSource_Settings.md) | Gets or sets the settings. |
|   | [TypeId](P_Spotfire_Dxp_Data_DataSource_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Connect](M_Spotfire_Dxp_Data_DataSource_Connect.md) | Creates a DataSourceConnection, using the specified serviceProvider and the settings in this data source instance. If needed, and allowed by the current prompt mode, the user may be prompted for additional settings.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [ConnectWithDelayedPrompting](M_Spotfire_Dxp_Data_DataSource_ConnectWithDelayedPrompting.md) | Creates a DataSourceConnection, using the specified serviceProvider and the settings in this data source instance. If needed, and allowed by the current prompt mode, the user may be prompted for additional settings.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Import_TextFileDataSource_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object.(Overrides[FileDataSourceGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Data_Import_FileDataSource_GetObjectData.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)