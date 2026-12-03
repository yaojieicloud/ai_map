# DataNodeCollectionItem Property

| DataNodeCollectionItem Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the node at the given index.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract DataNode this[ int index ] { get; }
```

##### Parameters
indexType:SystemInt32The index of the node.
##### Return Value
Type:[DataNode](T_Spotfire_Dxp_Data_DataNode.md)The node at the given index.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if the index is less than zero or larger than or equal to count. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataNodeCollection Class](T_Spotfire_Dxp_Data_DataNodeCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)