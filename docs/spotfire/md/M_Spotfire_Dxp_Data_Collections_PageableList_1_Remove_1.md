# PageableListTRemove Method (T)

| PageableListTRemove Method (T) | Spotfire 15.1 API Reference |
| --- | --- |
Removes the first occurrence of a specific object from the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Remove( T item )
```

##### Parameters
itemType:[T](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)The object to remove from the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md). 

            The value can be null for reference types.
##### Return Value
Type:Booleantrueif item is successfully removed; otherwise,false. 

            This method also returnsfalseif item was not found in the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).
##### Implements
ICollectionTRemove(T)
## Remarks

---
This method performs a linear search; therefore, this method is an O(n) operation, 

            where n is[Count](P_Spotfire_Dxp_Data_Collections_PageableList_1_Count.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Remove Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)