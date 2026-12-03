# DataRowReaderColumnCollection Class

| DataRowReaderColumnCollection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a collection of the[DataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)s that a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)returns.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataRowReaderColumnCollectionNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [FindAll](M_Spotfire_Dxp_Data_DataRowReaderColumnCollection_FindAll.md) | Find all columns that match the search expression. |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_DataRowReaderColumnCollection_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)