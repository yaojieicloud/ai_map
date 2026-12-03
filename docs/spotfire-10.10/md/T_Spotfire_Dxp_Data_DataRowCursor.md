# DataRowCursor Class

| DataRowCursor Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Class for sequential scanning through the rows of a data set

            defined by a collection of columns.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataRowCursorNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class DataRowCursor : IEnumerable<DataRow>, IEnumerable, IEnumerator<DataRow>, IDisposable, IEnumerator
```

The DataRowCursor type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataRowCursor](M_Spotfire_Dxp_Data_DataRowCursor__ctor.md) | Create a new data row cursor given a number of value cursors and an enumerator indexes. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CurrentIndex](P_Spotfire_Dxp_Data_DataRowCursor_CurrentIndex.md) | The current row index. |
|   | [ValueCount](P_Spotfire_Dxp_Data_DataRowCursor_ValueCount.md) | The number of columns in a row. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Data_DataRowCursor_Dispose.md) | Implements IDisposable. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [MoveNext](M_Spotfire_Dxp_Data_DataRowCursor_MoveNext.md) | Advances the enumerator to the next element of the collection. |
|   | [Reset](M_Spotfire_Dxp_Data_DataRowCursor_Reset.md) | Sets the enumerator to its initial position, which is before the first element in the collection. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | IEnumeratorDataRowCurrent | Gets the current datarow. |
|   | [IEnumeratorCurrent](P_Spotfire_Dxp_Data_DataRowCursor_System_Collections_IEnumerator_Current.md) | Gets the current element in the collection. |
|   | IEnumerableDataRowGetEnumerator | Gets the enumerator. |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_DataRowCursor_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)