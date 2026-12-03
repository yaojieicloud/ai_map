# PageableListTRemove Method (Object)

| PageableListTRemove Method (Object) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the first occurrence of a specific object from the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Remove Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)