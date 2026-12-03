# ColumnAggregation Class

| ColumnAggregation Class | Spotfire 15.1 API Reference |
| --- | --- |
A column aggregation is the combination of a[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)representing a column and
            a string holding an Aggregation Method name.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.TransformationsColumnAggregationNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class ColumnAggregation : ISerializable
```

The ColumnAggregation type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnAggregation](M_Spotfire_Dxp_Data_Transformations_ColumnAggregation__ctor.md) | Create a ColumnAggregation. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Aggregation](P_Spotfire_Dxp_Data_Transformations_ColumnAggregation_Aggregation.md) | Name of an Aggregation Method. |
|   | [Column](P_Spotfire_Dxp_Data_Transformations_ColumnAggregation_Column.md) | Signature of a column. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Transformations_ColumnAggregation_GetObjectData.md) | ISerializable implementation. |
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
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)