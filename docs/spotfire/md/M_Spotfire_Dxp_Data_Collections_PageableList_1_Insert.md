# PageableListTInsert Method (Int32, Object)

| PageableListTInsert Method (Int32, Object) | Spotfire 15.1 API Reference |
| --- | --- |
Inserts an element into the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)at the specified index.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Insert( int index, Object value )
```

##### Parameters
indexType:SystemInt32The zero-based index at which item should be inserted.valueType:SystemObjectThe object to insert.
##### Implements
IListInsert(Int32, Object)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the list is read-only |
| ArgumentOutOfRangeException | Thrown if index is less than 0 or index is greater than[Count](P_Spotfire_Dxp_Data_Collections_PageableList_1_Count.md). |
| ArgumentException | valueis of a type that is not assignable to the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md). |

## Remarks

---
Ifindexis equal toCount,itemis added to the end of the list.

            Otherwise, the complete list is re-created and the element inserted at the correct position.
This method is O(n), where n is Count.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Insert Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)