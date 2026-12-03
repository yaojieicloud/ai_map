# PageableListTAdd Method (T)

| PageableListTAdd Method (T) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds an object to the end of the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Add Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)