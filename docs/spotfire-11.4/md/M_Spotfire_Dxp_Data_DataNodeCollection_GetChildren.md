# DataNodeCollectionGetChildren Method (IEnumerableInt32)

| DataNodeCollectionGetChildren Method (IEnumerableInt32) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Get the child nodes given an enumeration of node indexes.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract DataNodeCollection GetChildren( IEnumerable<int> nodes )
```

##### Parameters
nodesType:System.Collections.GenericIEnumerableInt32The node indexes to get children for.
##### Return Value
Type:[DataNodeCollection](T_Spotfire_Dxp_Data_DataNodeCollection.md)A collection of the child nodes, could be empty.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the nodes argument was null. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataNodeCollection Class](T_Spotfire_Dxp_Data_DataNodeCollection.md)GetChildren Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)