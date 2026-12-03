# ColumnAggregation Class

| ColumnAggregation Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A column aggregation is the combination of a[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)representing a column and
            a string holding an Aggregation Method name.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.TransformationsColumnAggregationNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Transformations_ColumnAggregation_GetObjectData.md) | ISerializable implementation. |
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
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)