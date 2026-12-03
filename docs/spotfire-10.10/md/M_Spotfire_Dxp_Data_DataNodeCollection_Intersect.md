# DataNodeCollectionIntersect Method

| DataNodeCollectionIntersect Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Get the intersection of the node collections. The nodes must be defined on the

            same hierarchy level.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract DataNodeCollection Intersect( DataNodeCollection dataNodeCollection )
```

##### Parameters
dataNodeCollectionType:[Spotfire.Dxp.DataDataNodeCollection](T_Spotfire_Dxp_Data_DataNodeCollection.md)The node collection to intersect with.
##### Return Value
Type:[DataNodeCollection](T_Spotfire_Dxp_Data_DataNodeCollection.md)A collection of the nodes that intersect.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the dataNodeCollection argument was null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataNodeCollection Class](T_Spotfire_Dxp_Data_DataNodeCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)