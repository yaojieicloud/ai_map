# IndexSetRemoveIndex Method

| IndexSetRemoveIndex Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the index from the set. If the index is not in the set,

            nothing is changed.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void RemoveIndex( int index )
```

##### Parameters
indexType:SystemInt32Index
## Exceptions

---

| Exception | Condition |
| --- | --- |
| IndexOutOfRangeException | Ifindex>=[Capacity](P_Spotfire_Dxp_Data_IndexSet_Capacity.md). |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)