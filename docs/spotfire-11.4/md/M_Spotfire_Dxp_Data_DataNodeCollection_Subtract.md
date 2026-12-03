# DataNodeCollectionSubtract Method

| DataNodeCollectionSubtract Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Create a new node collection where the nodes in the argument collection are removed

            from this collection. The nodes must be defined on the

            same hierarchy level.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract DataNodeCollection Subtract( DataNodeCollection dataNodeCollection )
```

##### Parameters
dataNodeCollectionType:[Spotfire.Dxp.DataDataNodeCollection](T_Spotfire_Dxp_Data_DataNodeCollection.md)The node collection which defines which nodes

            to remove.
##### Return Value
Type:[DataNodeCollection](T_Spotfire_Dxp_Data_DataNodeCollection.md)A collection where the argument nodes are removed.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the dataNodeCollection argument was null. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataNodeCollection Class](T_Spotfire_Dxp_Data_DataNodeCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)