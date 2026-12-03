# IndexSetHasIndex Method

| IndexSetHasIndex Method | Spotfire 15.1 API Reference |
| --- | --- |
Returns a bool indicating if the index is a member of the set.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool HasIndex( int index )
```

##### Parameters
indexType:SystemInt32Index
##### Return Value
Type:BooleanTrue if the index is a member of the set
## Exceptions

---

| Exception | Condition |
| --- | --- |
| IndexOutOfRangeException | Ifindex>=[Capacity](P_Spotfire_Dxp_Data_IndexSet_Capacity.md). |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)