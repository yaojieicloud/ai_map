# DataSource Class

| DataSource Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Abstract class for data sources. Used when loading and saving linked data.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataSourceMore...Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public abstract class DataSource : ISerializable
```

The DataSource type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataSource](M_Spotfire_Dxp_Data_DataSource__ctor.md) | Initializes a new instance of the DataSource class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DocumentTitle](P_Spotfire_Dxp_Data_DataSource_DocumentTitle.md) | Gets a document title for the data returned from this data source with the current configuration. |
|   | [IsLinkable](P_Spotfire_Dxp_Data_DataSource_IsLinkable.md) | Gets a value indicating whether this instance supports linked data mode. |
|   | [IsPromptingAllowed](P_Spotfire_Dxp_Data_DataSource_IsPromptingAllowed.md) | Gets or sets a value indicating whether prompting is allowed is allowed for this data source instance. |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataSource_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection. |
|   | [Name](P_Spotfire_Dxp_Data_DataSource_Name.md) | Gets the display name of the data source. Same as the document title by default. |
|   | [ReuseSettingsWithoutPrompting](P_Spotfire_Dxp_Data_DataSource_ReuseSettingsWithoutPrompting.md) | Gets or sets a value indicating whether settings should be reused without prompting or not. Determines if the data source should be opened in silent mode, prompting the user only when necessary, or if the user should get a chance to modify the settings even if they are valid. |
|   | [TypeId](P_Spotfire_Dxp_Data_DataSource_TypeId.md) | Gets the type identifier for the data source. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Connect](M_Spotfire_Dxp_Data_DataSource_Connect.md) | Creates a DataSourceConnection, using the specified serviceProvider and the settings in this data source instance. If needed, and allowed by the current prompt mode, the user may be prompted for additional settings. |
|   | [ConnectCore](M_Spotfire_Dxp_Data_DataSource_ConnectCore.md) | Creates a DataSourceConnection, using the specified serviceProvider and the settings in this data source instance. If needed, and allowed by the current prompt mode, the user may be prompted for additional settings. |
|   | [ConnectWithDelayedPrompting](M_Spotfire_Dxp_Data_DataSource_ConnectWithDelayedPrompting.md) | Creates a DataSourceConnection, using the specified serviceProvider and the settings in this data source instance. If needed, and allowed by the current prompt mode, the user may be prompted for additional settings. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GenerateDataHistoryCore](M_Spotfire_Dxp_Data_DataSource_GenerateDataHistoryCore.md) | Create detail information for the DataSource. See DataHistoryBuilder for more information on how to add detailed information to the data history. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataSource_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
|   | [GetServiceT](M_Spotfire_Dxp_Data_DataSource_GetService__1.md) | Convenience method to fetch a service for inheritors. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [SupportsWebPromptingCore](M_Spotfire_Dxp_Data_DataSource_SupportsWebPromptingCore.md) | Override this method to indicate whether the data source supports prompting using a web UI. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Implementors of this class must be serializable.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataSource[Spotfire.Dxp.Application.ExtensionCustomDataSource](T_Spotfire_Dxp_Application_Extension_CustomDataSource.md)[Spotfire.Dxp.DataDataFlow](T_Spotfire_Dxp_Data_DataFlow.md)[Spotfire.Dxp.Data.ImportDatabaseDataSource](T_Spotfire_Dxp_Data_Import_DatabaseDataSource.md)[Spotfire.Dxp.Data.ImportDataTableDataSource](T_Spotfire_Dxp_Data_Import_DataTableDataSource.md)[Spotfire.Dxp.Data.ImportFileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md)[Spotfire.Dxp.Data.ImportInformationLinkDataSource](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md)[Spotfire.Dxp.Data.ImportSbdfLibraryDataSource](T_Spotfire_Dxp_Data_Import_SbdfLibraryDataSource.md)