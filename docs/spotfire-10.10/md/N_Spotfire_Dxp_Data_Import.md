# Spotfire.Dxp.Data.Import Namespace

| Spotfire.Dxp.Data.Import Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Data.Importnamespace contains classes for importing data and base classes for extending DXP with new data import capabilities.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [DatabaseDataSource](T_Spotfire_Dxp_Data_Import_DatabaseDataSource.md) | Class for all ADO.Net data providers. |
|   | [DatabaseDataSourceSettings](T_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings.md) | Settings for the DatabaseDataSource class. |
|   | [DataSourceFactory](T_Spotfire_Dxp_Data_Import_DataSourceFactory.md) | Base class for all factory classes that create DataSource instances. |
|   | [DataSourceFactoryT](T_Spotfire_Dxp_Data_Import_DataSourceFactory_1.md) | Template DataSourceFactory. |
|   | [DataSourceTypeIdentifiers](T_Spotfire_Dxp_Data_Import_DataSourceTypeIdentifiers.md) | Defines the type identifiers for built-in data sources. |
|   | [DataTableDataSource](T_Spotfire_Dxp_Data_Import_DataTableDataSource.md) | This class exposes a DataTable as a DataSource. Using it, existing tables can be duplicated, transformed and accessed through add operations (for example adding rows and adding columns). Note that this data source can only be used when a document is present and there exists one or more tables to use as source. |
|   | [FileDataSource](T_Spotfire_Dxp_Data_Import_FileDataSource.md) | Abstract base class for file data sources. |
|   | [FileDataSourceFactory](T_Spotfire_Dxp_Data_Import_FileDataSourceFactory.md) | Base class for all factory classes that create FileDataSource instances. |
|   | [FileDataSourceFactoryT](T_Spotfire_Dxp_Data_Import_FileDataSourceFactory_1.md) | Template FileDataSourceFactory. |
|   | [ImportContext](T_Spotfire_Dxp_Data_Import_ImportContext.md) | This is a context object that is used by a DataTransformation during import. It is used to gain access to the services provided by the application. It can be accessed from the AnalysisApplication object. |
|   | [InformationLinkDataSource](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md) | Data source for information links. |
|   | [InformationLinkDescriptor](T_Spotfire_Dxp_Data_Import_InformationLinkDescriptor.md) | Container class for information around InformationLink. InformationModelElementDescriptor for information on common element properties. |
|   | [InformationLinkDescriptorCollection](T_Spotfire_Dxp_Data_Import_InformationLinkDescriptorCollection.md) | Collection of InformationLinkDescriptors |
|   | [InformationLinkParameter](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md) | Defines a runtime parameter in an information link execution. |
|   | [InformationModelElementDescriptor](T_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor.md) | Container class for metadata around InformationModel elements. |
|   | [SbdfFileDataSource](T_Spotfire_Dxp_Data_Import_SbdfFileDataSource.md) | Data Source for SBDF files and streams. |
|   | [SbdfLibraryDataSource](T_Spotfire_Dxp_Data_Import_SbdfLibraryDataSource.md) | A SBDF data source that loads data from the library. |
|   | [StdfFileDataSource](T_Spotfire_Dxp_Data_Import_StdfFileDataSource.md) | Data Source for STDF files and streams. |
|   | [TextDataReaderSettings](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings.md) | Settings for the TextFileDataSource class. |
|   | [TextFileDataSource](T_Spotfire_Dxp_Data_Import_TextFileDataSource.md) | Data Source for delimited text files. Used when loading and saving linked data. Provides handle to a TextDataReader for text data retrieval. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [DataTableDataSourceUpdateBehavior](T_Spotfire_Dxp_Data_Import_DataTableDataSourceUpdateBehavior.md) | Represents the update behavior of a data table data source. |
|   | [TextDataReaderSettingsColumnNameNullValueReplacementType](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ColumnNameNullValueReplacementType.md) | Defines how null values should be replaced. |
