# PageableListTRemoveAt Method

| PageableListTRemoveAt Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the element at the specified index of the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void RemoveAt( int index )
```

##### Parameters
indexType:SystemInt32The zero-based index of the element to remove.
##### Implements
IListTRemoveAt(Int32)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the list is read-only |
| ArgumentOutOfRangeException | index is less than 0 or index is equal to or greater than[Count](P_Spotfire_Dxp_Data_Collections_PageableList_1_Count.md). |

## Remarks

---
This operation will cause the list to be completely re-created and the element atindexwill be removed.
This method is O(n), where n is Count.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)