# PageableListTRemove Method (Object)

| PageableListTRemove Method (Object) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the first occurrence of a specific object from the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Remove( Object value )
```

##### Parameters
valueType:SystemObjectThe object to remove from the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md). 

            The value can be null for reference types.
##### Return Value
Type:trueif item is successfully removed; otherwise,false. 

            This method also returnsfalseif item was not found in the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).
##### Implements
IListRemove(Object)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | valueis of a type that is not assignable to the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md). |

## Remarks

---
This method performs a linear search; therefore, this method is an O(n) operation, 

            where n is[Count](P_Spotfire_Dxp_Data_Collections_PageableList_1_Count.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Remove Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)