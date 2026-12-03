# DataTableSaveSettings Class

| DataTableSaveSettings Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Save settings for a data table. 
            This can be added or retrieved from the[DataTableSettings](P_Spotfire_Dxp_Data_DataSaveSettings_DataTableSettings.md)list.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataTableSaveSettingsNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(13, 0)] public sealed class DataTableSaveSettings : ISerializable
```

The DataTableSaveSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataTableSaveSettings](M_Spotfire_Dxp_Data_DataTableSaveSettings__ctor.md) | Initializes a new instance of the DataTableSaveSettings class. Creates a DataTableSaveSettings for a given DataTable. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ReuseSettingsWithoutPrompting](P_Spotfire_Dxp_Data_DataTableSaveSettings_ReuseSettingsWithoutPrompting.md) | Gets or sets a value indicating whether prompting should be performed when loading linked data. |
|   | [TableId](P_Spotfire_Dxp_Data_DataTableSaveSettings_TableId.md) | Gets the table identifier. |
|   | [UseLinkedData](P_Spotfire_Dxp_Data_DataTableSaveSettings_UseLinkedData.md) | Gets or sets a value indicating whether the table should be stored as linked data if possible. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataTableSaveSettings_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)