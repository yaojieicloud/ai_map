# DataValueTuple Class

| DataValueTuple Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a collection of data values that serves as input to produce a result value.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataValueTupleNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class DataValueTuple : IEnumerable<DataValue>, IEnumerable
```

The DataValueTuple type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Data_DataValueTuple_Count.md) | Gets the number of items in the collection. |
|   | [Item](P_Spotfire_Dxp_Data_DataValueTuple_Item.md) | Gets the data value at the given index. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_DataValueTuple_GetEnumerator.md) | Gets an enumerator over the items in the collection. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_DataValueTuple_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)