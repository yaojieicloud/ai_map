# IndexSetAnd Method (IndexSet)

| IndexSetAnd Method (IndexSet) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Performs a logical AND between this and that IndexSet.
Note: the method changes the internal state of this IndexSet
Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IndexSet And( IndexSet that )
```

##### Parameters
thatType:[Spotfire.Dxp.DataIndexSet](T_Spotfire_Dxp_Data_IndexSet.md)The IndexSet to AND with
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
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)And Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)