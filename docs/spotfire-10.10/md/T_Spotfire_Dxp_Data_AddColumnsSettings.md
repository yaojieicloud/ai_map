# AddColumnsSettings Class

| AddColumnsSettings Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class describes the settings used when performing the[AddColumns(DataSource, AddColumnsSettings)](M_Spotfire_Dxp_Data_DataTable_AddColumns.md)operation on a[DataTable](T_Spotfire_Dxp_Data_DataTable.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataAddColumnsSettingsNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(31, 0)] [ImmutableAttribute] public sealed class AddColumnsSettings : ISerializable
```

The AddColumnsSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddColumnsSettings(IDictionaryDataColumnSignature, DataColumnSignature, JoinType, IEnumerableDataColumnSignature)](M_Spotfire_Dxp_Data_AddColumnsSettings__ctor_2.md) | Initializes a new instance of the AddColumnsSettings class. Settings for adding columns to a DataTable using the AddColumns(DataSource, AddColumnsSettings) method. |
|   | [AddColumnsSettings(DataTable, DataSource, JoinType)](M_Spotfire_Dxp_Data_AddColumnsSettings__ctor.md) | Initializes a new instance of the AddColumnsSettings class. Settings for adding columns to a DataTable using the AddColumns(DataSource, AddColumnsSettings) method. This method performs an automatic match. |
|   | [AddColumnsSettings(IDictionaryDataColumnSignature, DataColumnSignature, JoinType, IEnumerableDataColumnSignature, Boolean)](M_Spotfire_Dxp_Data_AddColumnsSettings__ctor_3.md) | Initializes a new instance of the AddColumnsSettings class. Settings for adding columns to a DataTable using the AddColumns(DataSource, AddColumnsSettings) method. |
|   | [AddColumnsSettings(DataTable, DataSource, JoinType, Boolean)](M_Spotfire_Dxp_Data_AddColumnsSettings__ctor_1.md) | Initializes a new instance of the AddColumnsSettings class. Settings for adding columns to a DataTable using the AddColumns(DataSource, AddColumnsSettings) method. This method performs an automatic match. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [IgnoredColumns](P_Spotfire_Dxp_Data_AddColumnsSettings_IgnoredColumns.md) | Gets the signatures for the columns in the added data that should be ignored, i.e. not part of the resulting columns. |
|   | [JoinType](P_Spotfire_Dxp_Data_AddColumnsSettings_JoinType.md) | Gets the type of join to perform. |
|   | [Map](P_Spotfire_Dxp_Data_AddColumnsSettings_Map.md) | Gets the join condition between columns in the original data (keys) and columns in the added data (values). |
|   | [TreatEmptyValuesAsEqual](P_Spotfire_Dxp_Data_AddColumnsSettings_TreatEmptyValuesAsEqual.md) | Gets a value indicating whether empty values should be treated as equal when performing the join. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WithIgnoredColumns](M_Spotfire_Dxp_Data_AddColumnsSettings_WithIgnoredColumns.md) | Creates a copy of this AddColumnsSettings instance, with new IgnoredColumns. |
|   | [WithJoinType](M_Spotfire_Dxp_Data_AddColumnsSettings_WithJoinType.md) | Creates a copy of this AddColumnsSettings instance, with a new JoinType. |
|   | [WithMap](M_Spotfire_Dxp_Data_AddColumnsSettings_WithMap.md) | Creates a copy of this AddColumnsSettings instance, with a new Map. |
|   | [WithTreatEmptyValuesAsEqual](M_Spotfire_Dxp_Data_AddColumnsSettings_WithTreatEmptyValuesAsEqual.md) | Creates a copy of this AddColumnsSettings instance, with a new TreatEmptyValuesAsEqual setting. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_AddColumnsSettings_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)