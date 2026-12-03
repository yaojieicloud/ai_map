# DataValueCollection Class

| DataValueCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
A collection of the row values in a[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataValueCollectionNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public abstract class DataValueCollection : ISerializable
```

The DataValueCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Comparer](P_Spotfire_Dxp_Data_DataValueCollection_Comparer.md) | Gets the comparer which should be used to compare row values. |
|   | [Count](P_Spotfire_Dxp_Data_DataValueCollection_Count.md) | Gets the number of values in the collection. |
|   | [DataType](P_Spotfire_Dxp_Data_DataValueCollection_DataType.md) | Gets the data type of the values in the collection. |
|   | [Formatter](P_Spotfire_Dxp_Data_DataValueCollection_Formatter.md) | Gets the formatter which should be used for format row values.. |
|   | [InvalidRows](P_Spotfire_Dxp_Data_DataValueCollection_InvalidRows.md) | Gets the invalid rows in the collection, as an IndexSet. |
|   | [ValidRows](P_Spotfire_Dxp_Data_DataValueCollection_ValidRows.md) | Gets the valid rows in the collection, as an IndexSet. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [FindNumericRange](M_Spotfire_Dxp_Data_DataValueCollection_FindNumericRange.md) | Finds the minimum and maximum numeric values in a subset of the rows. |
|   | [FindRowsInNumericRange](M_Spotfire_Dxp_Data_DataValueCollection_FindRowsInNumericRange.md) | Finds all rows with values in a given numeric range. |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_DataValueCollection_GetEnumerator.md) | Enumerate over all the data value in the collection. |
|   | [GetFormattedValue(Int32)](M_Spotfire_Dxp_Data_DataValueCollection_GetFormattedValue.md) | Obsolete.Gets the formatted value for a given row using the default formatter. |
|   | [GetFormattedValue(Int32, IDataFormatter)](M_Spotfire_Dxp_Data_DataValueCollection_GetFormattedValue_1.md) | Obsolete.Gets the formatted value for a given row. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetMaxNumericValue](M_Spotfire_Dxp_Data_DataValueCollection_GetMaxNumericValue.md) | Gets the maximum numeric value in a subset of the rows. |
|   | [GetMaxValue](M_Spotfire_Dxp_Data_DataValueCollection_GetMaxValue.md) | Gets the maximum value of all the rows. |
|   | [GetMaxValue(IEnumerableInt32)](M_Spotfire_Dxp_Data_DataValueCollection_GetMaxValue_1.md) | Gets the maximum value in a subset of the rows. |
|   | [GetMinNumericValue](M_Spotfire_Dxp_Data_DataValueCollection_GetMinNumericValue.md) | Gets the minimum numeric value within in a subset of the rows. |
|   | [GetMinValue](M_Spotfire_Dxp_Data_DataValueCollection_GetMinValue.md) | Gets the minimum value of all the rows. |
|   | [GetMinValue(IEnumerableInt32)](M_Spotfire_Dxp_Data_DataValueCollection_GetMinValue_1.md) | Gets the minimum value in a subset of the rows. |
|   | [GetNumericValue](M_Spotfire_Dxp_Data_DataValueCollection_GetNumericValue.md) | Obsolete.Gets the numeric (double) value for a given row. |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataValueCollection_GetObjectData.md) | Implements ISerializable. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [GetValue](M_Spotfire_Dxp_Data_DataValueCollection_GetValue.md) | Obsolete.Gets the value at a given index. |
|   | [IsInvalid](M_Spotfire_Dxp_Data_DataValueCollection_IsInvalid.md) | Obsolete.Checks if a given row is invalid. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)