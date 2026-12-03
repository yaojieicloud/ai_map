# DataRowCursor Class

| DataRowCursor Class | Spotfire 15.1 API Reference |
| --- | --- |
Class for sequential scanning through the rows of a data set

            defined by a collection of columns.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataRowCursorNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
|   | [IEnumeratorCurrent](P_Spotfire_Dxp_Data_DataRowCursor_System_Collections_IEnumerator_Current.md) | Gets the element in the collection at the current position of the enumerator. |
|   | IEnumerableDataRowGetEnumerator | Gets the enumerator. |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_DataRowCursor_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)