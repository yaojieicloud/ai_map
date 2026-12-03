# PageableListTInsert Method (Int32, T)

| PageableListTInsert Method (Int32, T) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Inserts an element into the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)at the specified index.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Insert( int index, T item )
```

##### Parameters
indexType:SystemInt32The zero-based index at whichitemshould be inserted.itemType:[T](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)The object to insert. The value can be null for reference types.
##### Implements
IListTInsert(Int32, T)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the list is read-only |
| ArgumentOutOfRangeException | Thrown ifindexis less than 0 or index is greater than[Count](P_Spotfire_Dxp_Data_Collections_PageableList_1_Count.md). |

## Remarks

---
Ifindexis equal toCount,itemis added to the end of the list.

            Otherwise, the complete list is re-created and the element inserted at the correct position.
This method is O(n), where n is Count.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Insert Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)