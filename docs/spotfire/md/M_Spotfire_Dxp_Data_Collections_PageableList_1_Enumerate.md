# PageableListTEnumerate Method

| PageableListTEnumerate Method | Spotfire 15.1 API Reference |
| --- | --- |
Returns an enumerator that iterate through the given elements.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IEnumerable<T> Enumerate( IndexSet indexes )
```

##### Parameters
indexesType:[Spotfire.Dxp.DataIndexSet](T_Spotfire_Dxp_Data_IndexSet.md)The elements that shall be returned.
##### Return Value
Type:IEnumerable[T](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)An[T:System.Collections.Generic.IEnumerable<T>]object that can be used to iterate through the collection.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the list is not read-only |
| ArgumentException | Thrown ifindexesis null |

## Remarks

---
The collection must be in read-only state when usingEnumerate(IndexSet).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)