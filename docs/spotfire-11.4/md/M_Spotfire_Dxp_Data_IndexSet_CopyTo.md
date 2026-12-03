# IndexSetCopyTo Method

| IndexSetCopyTo Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Copies the indexes in the set to the array starting

            at the offset.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void CopyTo( int[] array, int index )
```

##### Parameters
arrayType:SystemInt32Int32 arrayindexType:SystemInt32Array offset
## Exceptions

---

| Exception | Condition |
| --- | --- |
| IndexOutOfRangeException | If[Capacity](P_Spotfire_Dxp_Data_IndexSet_Capacity.md)+index>array.Length. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)