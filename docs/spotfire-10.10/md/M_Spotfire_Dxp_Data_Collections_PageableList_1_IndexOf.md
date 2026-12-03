# PageableListTIndexOf Method (Object)

| PageableListTIndexOf Method (Object) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Searches for the specified object and returns the 

            zero-based index of the first occurrence within the entire[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)IndexOf Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)