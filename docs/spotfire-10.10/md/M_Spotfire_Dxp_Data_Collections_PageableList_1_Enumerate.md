# PageableListTEnumerate Method

| PageableListTEnumerate Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Returns an enumerator that iterate through the given elements.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)