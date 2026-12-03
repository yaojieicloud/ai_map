# IndexSetSubtract Method (IndexSet, IndexSet)

| IndexSetSubtract Method (IndexSet, IndexSet) | Spotfire 15.1 API Reference |
| --- | --- |
Returns a new IndexSet that is a subtraction between two IndexSet.

            In other words, the new IndexSet is a copy ofset1without the indexes inset2.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static IndexSet Subtract( IndexSet set1, IndexSet set2 )
```

##### Parameters
set1Type:[Spotfire.Dxp.DataIndexSet](T_Spotfire_Dxp_Data_IndexSet.md)The first IndexSet.set2Type:[Spotfire.Dxp.DataIndexSet](T_Spotfire_Dxp_Data_IndexSet.md)The second IndexSet.
##### Return Value
Type:[IndexSet](T_Spotfire_Dxp_Data_IndexSet.md)A new IndexSet
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Ifset1.[Capacity](P_Spotfire_Dxp_Data_IndexSet_Capacity.md)not equalsset2.[Capacity](P_Spotfire_Dxp_Data_IndexSet_Capacity.md). |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)Subtract Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)