# IndexSetRemoveIndexes Method (Int32, Int32)

| IndexSetRemoveIndexes Method (Int32, Int32) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes a range of indexes from the set.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)RemoveIndexes Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)