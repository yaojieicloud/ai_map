# NodeToRowIndexMap Class

| NodeToRowIndexMap Class | Spotfire 15.1 API Reference |
| --- | --- |
A mapping between the rows in the column/table and the
            nodes in a hierarchy level.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataNodeToRowIndexMapNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class NodeToRowIndexMap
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)