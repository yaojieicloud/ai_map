# IndexSetRemoveIndexes Method (Int32, Int32)

| IndexSetRemoveIndexes Method (Int32, Int32) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes a range of indexes from the set.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void RemoveIndexes( int startIndex, int count )
```

##### Parameters
startIndexType:SystemInt32First index in the rangecountType:SystemInt32Number of indexes in the range
## Exceptions

---

| Exception | Condition |
| --- | --- |
| IndexOutOfRangeException | If any index in the range (startIndex..(startIndex+count- 1)) >=[Capacity](P_Spotfire_Dxp_Data_IndexSet_Capacity.md). |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)RemoveIndexes Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)