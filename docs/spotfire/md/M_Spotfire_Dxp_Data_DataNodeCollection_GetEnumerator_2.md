# DataNodeCollectionGetEnumerator Method (IEnumerableInt32, IDataNodeProducer)

| DataNodeCollectionGetEnumerator Method (IEnumerableInt32, IDataNodeProducer) | Spotfire 15.1 API Reference |
| --- | --- |
Get an enumerator of a subset of the nodes in the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataNodeCollection Class](T_Spotfire_Dxp_Data_DataNodeCollection.md)GetEnumerator Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)