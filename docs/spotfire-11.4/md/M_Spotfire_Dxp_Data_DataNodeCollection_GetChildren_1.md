# DataNodeCollectionGetChildren Method (Int32)

| DataNodeCollectionGetChildren Method (Int32) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Get the child nodes given a node index.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract DataNodeCollection GetChildren( int nodeIndex )
```

##### Parameters
nodeIndexType:SystemInt32The node index.
##### Return Value
Type:[DataNodeCollection](T_Spotfire_Dxp_Data_DataNodeCollection.md)A collection of child nodes, could be empty.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if the node index is less than zero or greater than or equal to count. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataNodeCollection Class](T_Spotfire_Dxp_Data_DataNodeCollection.md)GetChildren Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)