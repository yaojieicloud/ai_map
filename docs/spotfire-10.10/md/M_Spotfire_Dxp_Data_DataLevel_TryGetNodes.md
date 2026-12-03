# DataLevelTryGetNodes Method

| DataLevelTryGetNodes Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the nodes of this level.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataLevel Class](T_Spotfire_Dxp_Data_DataLevel.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)