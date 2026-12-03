# RowSelection Class

| RowSelection Class | Spotfire 15.1 API Reference |
| --- | --- |
This is a representation of a selection of rows in a table.

            It is currently created from an enumeration of row

            indexes or[IndexSet](T_Spotfire_Dxp_Data_IndexSet.md)but may be extended in the future to support symbolic marking.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataRowSelectionNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [NotPersistedAttribute] [ImmutableAttribute] public sealed class RowSelection : ISerializable
```

The RowSelection type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [RowSelection(IndexSet)](M_Spotfire_Dxp_Data_RowSelection__ctor.md) | Initializes a new instance of the RowSelection class. |
|   | [RowSelection(Int32, IEnumerableInt32)](M_Spotfire_Dxp_Data_RowSelection__ctor_1.md) | Initializes a new instance of the RowSelection class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ExcludedRowCount](P_Spotfire_Dxp_Data_RowSelection_ExcludedRowCount.md) | Gets the number of excluded rows. |
|   | [IncludedRowCount](P_Spotfire_Dxp_Data_RowSelection_IncludedRowCount.md) | Gets the number of included rows. |
|   | [IsEmpty](P_Spotfire_Dxp_Data_RowSelection_IsEmpty.md) | Gets a value indicating whether the row selection does not contain any rows or not. |
|   | [IsFull](P_Spotfire_Dxp_Data_RowSelection_IsFull.md) | Gets a value indicating whether the row selection contains all rows or not. |
|   | [TotalRowCount](P_Spotfire_Dxp_Data_RowSelection_TotalRowCount.md) | Gets the total number of rows in the table that this row selection refers to. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AsIndexSet](M_Spotfire_Dxp_Data_RowSelection_AsIndexSet.md) | Gets the row selection as an IndexSet. |
|   | [Combine](M_Spotfire_Dxp_Data_RowSelection_Combine.md) | Combine using the specified operation two row selections to create a new combined row selection. |
|   | [Equals](M_Spotfire_Dxp_Data_RowSelection_Equals.md) | Determines whether the specified Object is equal to the current Object.(OverridesObjectEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Data_RowSelection_GetHashCode.md) | Serves as a hash function for a particular type. GetHashCode is suitable for use in hashing algorithms and data structures like a hash table.(OverridesObjectGetHashCode.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_RowSelection_GetObjectData.md) | Implements ISerializable |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ToString](M_Spotfire_Dxp_Data_RowSelection_ToString.md) | Returns a String that represents the current Object.(OverridesObjectToString.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)