# DataSaveSettings Class

| DataSaveSettings Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Container for data-related save settings. This class is set on the[DataManager](T_Spotfire_Dxp_Data_DataManager.md)class and defines how the data should be stored when
            saving the document.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataSaveSettingsNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(13, 0)] public sealed class DataSaveSettings : ISerializable
```

The DataSaveSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataSaveSettings(DataManager)](M_Spotfire_Dxp_Data_DataSaveSettings__ctor.md) | Initializes a new instance of the DataSaveSettings class. |
|   | [DataSaveSettings(DataManager, DataSaveSettings)](M_Spotfire_Dxp_Data_DataSaveSettings__ctor_1.md) | Initializes a new instance of the DataSaveSettings class. Combines the default save settings for a Data Manager with an old (possibly outdated) set of settings. This is used create a new DataSaveSettings where all the obsolete settings has been removed but the valid settings are still there. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ConfigurePrompting](P_Spotfire_Dxp_Data_DataSaveSettings_ConfigurePrompting.md) | Gets or sets a value indicating whether prompting for settings should be performed for tables with linked data. |
|   | [DataTableSettings](P_Spotfire_Dxp_Data_DataSaveSettings_DataTableSettings.md) | Gets a mutable list of DataTableSaveSettings for the DataTables in the DataManager. |
|   | [EmbedAllSourceData](P_Spotfire_Dxp_Data_DataSaveSettings_EmbedAllSourceData.md) | Gets or sets a value indicating whether all tables with source data shall be saved in embedded mode. |
|   | [KeepMarkingsTagsAndBookmarks](P_Spotfire_Dxp_Data_DataSaveSettings_KeepMarkingsTagsAndBookmarks.md) | Gets or sets a value indicating whether markings, tags and bookmarks shall be kept for tables with linked data. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AreApplicable](M_Spotfire_Dxp_Data_DataSaveSettings_AreApplicable.md) | Checks if the save settings are applicable to the tables in a given DataManager. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataSaveSettings_GetObjectData.md) | Implements ISerializable. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetDataTableSettings](M_Spotfire_Dxp_Data_DataSaveSettings_TryGetDataTableSettings.md) | Try and get the settings for a specified table. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)