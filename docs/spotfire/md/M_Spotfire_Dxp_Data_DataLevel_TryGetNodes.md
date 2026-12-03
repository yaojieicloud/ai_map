# DataLevelTryGetNodes Method

| DataLevelTryGetNodes Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the nodes of this level.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract bool TryGetNodes( int nodeCountLimit, out DataNodeCollection nodes )
```

##### Parameters
nodeCountLimitType:SystemInt32The maximum number of nodes allowed. The value

            is used only if the level is not materialized at the time of the call.nodesType:[Spotfire.Dxp.DataDataNodeCollection](T_Spotfire_Dxp_Data_DataNodeCollection.md)The node collection.
##### Return Value
Type:BooleanTrue if the nodes could be retrieved; otherwise, false.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if the nodeCountLimit is less than zero. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataLevel Class](T_Spotfire_Dxp_Data_DataLevel.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)