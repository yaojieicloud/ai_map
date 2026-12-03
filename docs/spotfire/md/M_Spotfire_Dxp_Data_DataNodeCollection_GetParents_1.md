# DataNodeCollectionGetParents Method (Int32)

| DataNodeCollectionGetParents Method (Int32) | Spotfire 15.1 API Reference |
| --- | --- |
Get the parent nodes given a node index.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract DataNodeCollection GetParents( int nodeIndex )
```

##### Parameters
nodeIndexType:SystemInt32The node index.
##### Return Value
Type:[DataNodeCollection](T_Spotfire_Dxp_Data_DataNodeCollection.md)A collection of the parent nodes, could be empty.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if the node index is less than zero or greater than or equal to count. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataNodeCollection Class](T_Spotfire_Dxp_Data_DataNodeCollection.md)GetParents Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)