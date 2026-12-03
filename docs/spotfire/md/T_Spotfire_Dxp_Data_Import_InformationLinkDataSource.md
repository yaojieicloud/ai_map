# InformationLinkDataSource Class

| InformationLinkDataSource Class | Spotfire 15.1 API Reference |
| --- | --- |
Data source for information links.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)Spotfire.Dxp.Data.ImportInformationLinkDataSourceNamespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class InformationLinkDataSource : DataSource
```

The InformationLinkDataSource type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [InformationLinkDataSource](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource__ctor.md) | Initializes a new instance of the InformationLinkDataSource class. |
|   | [InformationLinkDataSource(Guid)](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource__ctor_2.md) | Initializes a new instance of the InformationLinkDataSource class. |
|   | [InformationLinkDataSource(String)](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource__ctor_5.md) | Obsolete.Initializes a new instance of the InformationLinkDataSource class. |
|   | [InformationLinkDataSource(LibraryItem)](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource__ctor_1.md) | Initializes a new instance of the InformationLinkDataSource class. |
|   | [InformationLinkDataSource(Guid, IEnumerableInformationLinkParameter)](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource__ctor_3.md) | Initializes a new instance of the InformationLinkDataSource class. |
|   | [InformationLinkDataSource(String, IListInformationLinkParameter)](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource__ctor_6.md) | Obsolete.Initializes a new instance of the InformationLinkDataSource class. |
|   | [InformationLinkDataSource(Guid, IEnumerableInformationLinkParameter, String)](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource__ctor_4.md) | Initializes a new instance of the InformationLinkDataSource class. |
|   | [InformationLinkDataSource(String, IListInformationLinkParameter, String)](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource__ctor_7.md) | Obsolete.Initializes a new instance of the InformationLinkDataSource class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DocumentTitle](P_Spotfire_Dxp_Data_Import_InformationLinkDataSource_DocumentTitle.md) | Gets a document title for the data returned from this data source with the current configuration.(Overrides[DataSourceDocumentTitle](P_Spotfire_Dxp_Data_DataSource_DocumentTitle.md).) |
|   | [Id](P_Spotfire_Dxp_Data_Import_InformationLinkDataSource_Id.md) | Gets or sets the id of a referenced information link stored on the server. |
|   | [InformationLinkId](P_Spotfire_Dxp_Data_Import_InformationLinkDataSource_InformationLinkId.md) | Obsolete.Gets or sets the id of a referenced information link stored on the server. |
|   | [IsLinkable](P_Spotfire_Dxp_Data_Import_InformationLinkDataSource_IsLinkable.md) | Returns true to indicate that this instance supports linked data mode.(Overrides[DataSourceIsLinkable](P_Spotfire_Dxp_Data_DataSource_IsLinkable.md).) |
|   | [IsPromptingAllowed](P_Spotfire_Dxp_Data_DataSource_IsPromptingAllowed.md) | Gets or sets a value indicating whether prompting is allowed is allowed for this data source instance.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataSource_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataSource_Name.md) | Gets the display name of the data source. Same as the document title by default.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [Parameters](P_Spotfire_Dxp_Data_Import_InformationLinkDataSource_Parameters.md) | Gets or sets a list of parameters that are applied when executing the information link. Parameters for elements that are not included in the information link will be ignored. If prompting is enabled a parameter is used as default value in a prompt step if the target element is the same. If prompting is not enabled, the parameters will be applied unchanged, unless prompt values were saved in the document previously. Parameters for elements not included in any prompt steps are applied unchanged (also in the prompt steps). The parameters are persisted with the data source when saving an analysis, and are re-applied when opening the same analysis. See InformationLinkParameter for a description on how to create a parameter. This argument is optional and may be set to CopynullAddLanguageTabSet("ID0EABAAEDA");. |
|   | [ReuseSettingsWithoutPrompting](P_Spotfire_Dxp_Data_DataSource_ReuseSettingsWithoutPrompting.md) | Gets or sets a value indicating whether settings should be reused without prompting or not. Determines if the data source should be opened in silent mode, prompting the user only when necessary, or if the user should get a chance to modify the settings even if they are valid.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [TypeId](P_Spotfire_Dxp_Data_DataSource_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [BrowseForInformationLink](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource_BrowseForInformationLink.md) | Lets the user browse or search for an information link. |
|   | [Connect](M_Spotfire_Dxp_Data_DataSource_Connect.md) | Creates a DataSourceConnection, using the specified serviceProvider and the settings in this data source instance. If needed, and allowed by the current prompt mode, the user may be prompted for additional settings.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [ConnectWithDelayedPrompting](M_Spotfire_Dxp_Data_DataSource_ConnectWithDelayedPrompting.md) | Creates a DataSourceConnection, using the specified serviceProvider and the settings in this data source instance. If needed, and allowed by the current prompt mode, the user may be prompted for additional settings.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [FindAll](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource_FindAll.md) | Call this method with a search expression to get a collection of InformationLinkDescriptors matching the expression. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetInformationLinkDescriptor(Guid)](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource_GetInformationLinkDescriptor.md) | Get an InformationLinkDescriptor corresponding to given identifier. |
|   | [GetInformationLinkDescriptor(String)](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource_GetInformationLinkDescriptor_1.md) | Obsolete.Get an InformationLinkDescriptor corresponding to given identifier. |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Import_InformationLinkDataSource_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object.(Overrides[DataSourceGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Data_DataSource_GetObjectData.md).) |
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