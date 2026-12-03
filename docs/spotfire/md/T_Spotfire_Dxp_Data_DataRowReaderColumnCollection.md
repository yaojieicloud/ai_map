# DataRowReaderColumnCollection Class

| DataRowReaderColumnCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a collection of the[DataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)s that a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)returns.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataRowReaderColumnCollectionNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class DataRowReaderColumnCollection : IEnumerable<DataRowReaderColumn>, IEnumerable
```

The DataRowReaderColumnCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Data_DataRowReaderColumnCollection_Count.md) | Gets the number of columns. |
|   | [ItemInt32](P_Spotfire_Dxp_Data_DataRowReaderColumnCollection_Item.md) | Gets the column at the specified index in the collection. |
|   | [ItemString](P_Spotfire_Dxp_Data_DataRowReaderColumnCollection_Item_1.md) | Gets the column with the specified name |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [FindAll](M_Spotfire_Dxp_Data_DataRowReaderColumnCollection_FindAll.md) | Find all columns that match the search expression. |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_DataRowReaderColumnCollection_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetColumn(String, DataRowReaderColumn)](M_Spotfire_Dxp_Data_DataRowReaderColumnCollection_TryGetColumn_1.md) | Try to find a column which matches the column name. |
|   | [TryGetColumn(DataColumnSignature, DataRowReaderColumn)](M_Spotfire_Dxp_Data_DataRowReaderColumnCollection_TryGetColumn.md) | Try to find a column which matches the column signature. |
|   | [TryGetColumnAllowingDifferentTypes](M_Spotfire_Dxp_Data_DataRowReaderColumnCollection_TryGetColumnAllowingDifferentTypes.md) | Try to find a column which matches the column signature. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_DataRowReaderColumnCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
Top
## Remarks

---
This collection can be retrieved from the[Columns](P_Spotfire_Dxp_Data_DataRowReader_Columns.md)property.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)