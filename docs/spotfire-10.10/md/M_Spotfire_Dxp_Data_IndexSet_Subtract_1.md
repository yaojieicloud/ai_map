# IndexSetSubtract Method (IndexSet, IndexSet)

| IndexSetSubtract Method (IndexSet, IndexSet) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Returns a new IndexSet that is a subtraction between two IndexSet.

            In other words, the new IndexSet is a copy ofset1without the indexes inset2.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)Subtract Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)