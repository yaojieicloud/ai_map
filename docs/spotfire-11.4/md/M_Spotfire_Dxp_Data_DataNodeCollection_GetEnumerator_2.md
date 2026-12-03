# DataNodeCollectionGetEnumerator Method (IEnumerableInt32, IDataNodeProducer)

| DataNodeCollectionGetEnumerator Method (IEnumerableInt32, IDataNodeProducer) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Get an enumerator of a subset of the nodes in the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataNodeCollection Class](T_Spotfire_Dxp_Data_DataNodeCollection.md)GetEnumerator Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)