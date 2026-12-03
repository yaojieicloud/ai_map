# PageableListTIndexOf Method (Object)

| PageableListTIndexOf Method (Object) | Spotfire 15.1 API Reference |
| --- | --- |
Searches for the specified object and returns the 

            zero-based index of the first occurrence within the entire[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int IndexOf( Object value )
```

##### Parameters
valueType:SystemObjectThe object to locate in the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).
##### Return Value
Type:Int32The zero-based index of the first occurrence of item within the entire[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)if found; otherwise, -1.
##### Implements
IListIndexOf(Object)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | valueis of a type that is not assignable to the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md). |

## Remarks

---
IndexOf(Object)makes a linear search to find the first occurence ofitem; 

            therefore, this method is an O(n) operation, where n is[Count](P_Spotfire_Dxp_Data_Collections_PageableList_1_Count.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)IndexOf Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)