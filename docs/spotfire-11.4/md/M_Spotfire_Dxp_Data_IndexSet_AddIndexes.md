# IndexSetAddIndexes Method (IEnumerableInt32)

| IndexSetAddIndexes Method (IEnumerableInt32) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds the specified indexes to the set.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void AddIndexes( IEnumerable<int> indexes )
```

##### Parameters
indexesType:System.Collections.GenericIEnumerableInt32The indexes.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| IndexOutOfRangeException | If any index inindexes>=[Capacity](P_Spotfire_Dxp_Data_IndexSet_Capacity.md). |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)AddIndexes Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)