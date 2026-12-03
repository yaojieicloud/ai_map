# PageableListTAdd Method (T)

| PageableListTAdd Method (T) | Spotfire 15.1 API Reference |
| --- | --- |
Adds an object to the end of the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Add( T item )
```

##### Parameters
itemType:[T](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)The object to be added to the end of the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md). The value can be null for reference types.
##### Implements
ICollectionTAdd(T)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the list is read-only |

## Remarks

---
[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)acceptsnullas a valid value 

            for reference types and allows duplicate elements.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Add Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)