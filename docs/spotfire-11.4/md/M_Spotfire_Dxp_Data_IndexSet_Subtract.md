# IndexSetSubtract Method (IndexSet)

| IndexSetSubtract Method (IndexSet) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Subtracts that IndexSet from this one. In other words,

            the indexes in that IndexSet are removed from this.
Note: the method changes the internal state of this IndexSet
Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IndexSet Subtract( IndexSet that )
```

##### Parameters
thatType:[Spotfire.Dxp.DataIndexSet](T_Spotfire_Dxp_Data_IndexSet.md)The IndexSet to subtract
##### Return Value
Type:[IndexSet](T_Spotfire_Dxp_Data_IndexSet.md)This modified IndexSet
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Ifthat.[Capacity](P_Spotfire_Dxp_Data_IndexSet_Capacity.md)not equals[Capacity](P_Spotfire_Dxp_Data_IndexSet_Capacity.md). |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)Subtract Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)