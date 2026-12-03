# PageableListTIndexOf Method (T)

| PageableListTIndexOf Method (T) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Searches for the specified object and returns the 

            zero-based index of the first occurrence within the entire[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public int IndexOf( T item )
```

##### Parameters
itemType:[T](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)The object to locate in the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md). 

            The value can be null for reference types.
##### Return Value
Type:Int32The zero-based index of the first occurrence of item within the entire[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)if found; otherwise, -1.
##### Implements
IListTIndexOf(T)
## Remarks

---
IndexOf(T)makes a linear search to find the first occurence ofitem; 

            therefore, this method is an O(n) operation, where n is[Count](P_Spotfire_Dxp_Data_Collections_PageableList_1_Count.md).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)IndexOf Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)