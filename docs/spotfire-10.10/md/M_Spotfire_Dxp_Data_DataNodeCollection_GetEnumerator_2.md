# DataNodeCollectionGetEnumerator Method (IEnumerableInt32, IDataNodeProducer)

| DataNodeCollectionGetEnumerator Method (IEnumerableInt32, IDataNodeProducer) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Get an enumerator of a subset of the nodes in the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract IEnumerable<DataNode> GetEnumerator( IEnumerable<int> nodes, IDataNodeProducer dataNodeProducer )
```

##### Parameters
nodesType:System.Collections.GenericIEnumerableInt32An enumerator of the node indexes to enumerate.dataNodeProducerType:[Spotfire.Dxp.DataIDataNodeProducer](T_Spotfire_Dxp_Data_IDataNodeProducer.md)An[IDataNodeProducer](T_Spotfire_Dxp_Data_IDataNodeProducer.md)to create the DataNode

            used when enumerating.
##### Return Value
Type:IEnumerable[DataNode](T_Spotfire_Dxp_Data_DataNode.md)An enumerator of the nodes.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the dataNodeProducer argument was null. |
| ArgumentNullException | Thrown if the nodes argument was null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataNodeCollection Class](T_Spotfire_Dxp_Data_DataNodeCollection.md)GetEnumerator Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)