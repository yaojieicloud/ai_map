# IndexSetRemoveIndex Method

| IndexSetRemoveIndex Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the index from the set. If the index is not in the set,

            nothing is changed.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)