# AddRowsSettings Class

| AddRowsSettings Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class describes the settings used when performing the[AddRows(DataSource, AddRowsSettings)](M_Spotfire_Dxp_Data_DataTable_AddRows.md)operation on a[DataTable](T_Spotfire_Dxp_Data_DataTable.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataAddRowsSettingsNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(31, 0)] [ImmutableAttribute] public sealed class AddRowsSettings : ISerializable
```

The AddRowsSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddRowsSettings(IDictionaryDataColumnSignature, DataColumnSignature, IEnumerableDataColumnSignature)](M_Spotfire_Dxp_Data_AddRowsSettings__ctor_3.md) | Initializes a new instance of the AddRowsSettings class. Settings for adding rows to a DataTable using the AddRows(DataSource, AddRowsSettings) method. |
|   | [AddRowsSettings(DataTable, DataSource)](M_Spotfire_Dxp_Data_AddRowsSettings__ctor.md) | Initializes a new instance of the AddRowsSettings class. Settings for adding rows to a DataTable using the AddRows(DataSource, AddRowsSettings) method. This Constructor performs an automatic match, no columns are ignored. |
|   | [AddRowsSettings(IDictionaryDataColumnSignature, DataColumnSignature, IEnumerableDataColumnSignature, String, String)](M_Spotfire_Dxp_Data_AddRowsSettings__ctor_4.md) | Initializes a new instance of the AddRowsSettings class. Settings for adding rows to a DataTable using the AddRows(DataSource, AddRowsSettings) method. |
|   | [AddRowsSettings(DataTable, DataSource, String, String)](M_Spotfire_Dxp_Data_AddRowsSettings__ctor_1.md) | Initializes a new instance of the AddRowsSettings class. Settings for adding rows to a DataTable using the AddRows(DataSource, AddRowsSettings) method. This Constructor performs an automatic match, no columns are ignored. |
|   | [AddRowsSettings(IDictionaryDataColumnSignature, DataColumnSignature, IEnumerableDataColumnSignature, String, String, String)](M_Spotfire_Dxp_Data_AddRowsSettings__ctor_5.md) | Initializes a new instance of the AddRowsSettings class. Settings for adding rows to a DataTable using the AddRows(DataSource, AddRowsSettings) method. |
|   | [AddRowsSettings(DataTable, DataSource, String, String, String)](M_Spotfire_Dxp_Data_AddRowsSettings__ctor_2.md) | Initializes a new instance of the AddRowsSettings class. Settings for adding rows to a DataTable using the AddRows(DataSource, AddRowsSettings) method. This Constructor performs an automatic match, no columns are ignored. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateNewSourceColumn](P_Spotfire_Dxp_Data_AddRowsSettings_CreateNewSourceColumn.md) | Gets a value indicating whether a new origin column (containing the identifier values) should be created to identify the original and added rows. |
|   | [IgnoredColumns](P_Spotfire_Dxp_Data_AddRowsSettings_IgnoredColumns.md) | Gets the signatures for the columns in the added data that should not be included in the result. |
|   | [Map](P_Spotfire_Dxp_Data_AddRowsSettings_Map.md) | Gets the mapping between columns in the original data (keys) and columns in the added data (values). |
|   | [NewRowSourceValue](P_Spotfire_Dxp_Data_AddRowsSettings_NewRowSourceValue.md) | Gets the value (if any) to use to identify the added rows. |
|   | [OriginalRowSourceValue](P_Spotfire_Dxp_Data_AddRowsSettings_OriginalRowSourceValue.md) | Gets the value (if any) to use to identify the original rows. |
|   | [RowSourceColumnName](P_Spotfire_Dxp_Data_AddRowsSettings_RowSourceColumnName.md) | Gets the name (if any) of the origin column that should be created or used to identify the original and added rows. |
|   | [UseExistingSourceColumn](P_Spotfire_Dxp_Data_AddRowsSettings_UseExistingSourceColumn.md) | Gets a value indicating whether an existing origin column (containing the identifier values) should be used to identify the original and added rows. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WithCreatedRowSourceColumn](M_Spotfire_Dxp_Data_AddRowsSettings_WithCreatedRowSourceColumn.md) | Creates a copy of this AddRowsSettings instance, where CreateNewSourceColumn is true. |
|   | [WithExistingRowSourceColumn](M_Spotfire_Dxp_Data_AddRowsSettings_WithExistingRowSourceColumn.md) | Creates a copy of this AddRowsSettings instance, where UseExistingSourceColumn is true. |
|   | [WithIgnoredColumns](M_Spotfire_Dxp_Data_AddRowsSettings_WithIgnoredColumns.md) | Creates a copy of this AddRowsSettings instance, with new IgnoredColumns. |
|   | [WithMap](M_Spotfire_Dxp_Data_AddRowsSettings_WithMap.md) | Creates a copy of this AddRowsSettings instance, with a new Map. |
|   | [WithoutRowSourceColumn](M_Spotfire_Dxp_Data_AddRowsSettings_WithoutRowSourceColumn.md) | Creates a copy of this AddRowsSettings instance, without any RowSourceColumnName where both CreateNewSourceColumn and UseExistingSourceColumn will be false. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_AddRowsSettings_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)