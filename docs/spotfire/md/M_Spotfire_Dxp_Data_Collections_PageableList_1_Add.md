# PageableListTAdd Method (Object)

| PageableListTAdd Method (Object) | Spotfire 15.1 API Reference |
| --- | --- |
Adds an object to the end of the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int Add( Object value )
```

##### Parameters
valueType:SystemObjectThe object to be added to the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).
##### Return Value
Type:Int32The position into which the new element was inserted.
##### Implements
IListAdd(Object)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the list is read-only |
| ArgumentException | valueis of a type that is not assignable to the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md). |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Add Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)