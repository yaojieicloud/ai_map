# NodeToRowIndexMap Class

| NodeToRowIndexMap Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A mapping between the rows in the column/table and the
            nodes in a hierarchy level.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataNodeToRowIndexMapNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public sealed class NodeToRowIndexMap : ISerializable
```

The NodeToRowIndexMap type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [NodeCount](P_Spotfire_Dxp_Data_NodeToRowIndexMap_NodeCount.md) | Gets the number of nodes. |
|   | [RowCount](P_Spotfire_Dxp_Data_NodeToRowIndexMap_RowCount.md) | Gets the number of rows in the column/table that the hierarchy is based on. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetNodeIndex](M_Spotfire_Dxp_Data_NodeToRowIndexMap_GetNodeIndex.md) | Get the node that the row maps to. |
|   | [GetNodeIndexes](M_Spotfire_Dxp_Data_NodeToRowIndexMap_GetNodeIndexes.md) | Get the node indexes that the rows maps to. |
|   | [GetObjectData](M_Spotfire_Dxp_Data_NodeToRowIndexMap_GetObjectData.md) | Implements ISerializable. |
|   | [GetRowIndex](M_Spotfire_Dxp_Data_NodeToRowIndexMap_GetRowIndex.md) | Get the first row index that the node maps to. |
|   | [GetRowIndexes(Int32)](M_Spotfire_Dxp_Data_NodeToRowIndexMap_GetRowIndexes_1.md) | Get the row indexes that the node maps to. |
|   | [GetRowIndexes(IndexSet)](M_Spotfire_Dxp_Data_NodeToRowIndexMap_GetRowIndexes.md) | Get the row indexes that the nodes maps to. |
|   | [GetRowOccurrenceCount](M_Spotfire_Dxp_Data_NodeToRowIndexMap_GetRowOccurrenceCount.md) | Get the number of rows for the given node index. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)