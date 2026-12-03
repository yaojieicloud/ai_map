# IndexSetHasIndex Method

| IndexSetHasIndex Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Returns a bool indicating if the index is a member of the set.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)