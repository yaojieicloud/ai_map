# DataNode Class

| DataNode Class | Spotfire 15.1 API Reference |
| --- | --- |
A node in a[DataNodeCollection](T_Spotfire_Dxp_Data_DataNodeCollection.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataNodeNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public sealed class DataNode : IDataNodeProducer, ISerializable
```

The DataNode type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataNode](M_Spotfire_Dxp_Data_DataNode__ctor.md) | Initializes a new instance of the DataNode class. Create a new node from a node collection. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Children](P_Spotfire_Dxp_Data_DataNode_Children.md) | Gets the child nodes for this node. |
|   | [FormattedValue](P_Spotfire_Dxp_Data_DataNode_FormattedValue.md) | Gets the formatted value for the node. |
|   | [Parents](P_Spotfire_Dxp_Data_DataNode_Parents.md) | Gets the parent nodes for this node. |
|   | [Siblings](P_Spotfire_Dxp_Data_DataNode_Siblings.md) | Gets the sibling nodes for this node. |
|   | [Value](P_Spotfire_Dxp_Data_DataNode_Value.md) | Gets the value for the node. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataNode_GetObjectData.md) | Implements ISerializable. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Next](M_Spotfire_Dxp_Data_DataNode_Next.md) | Retrieve the next data node which may or may not be the same as the previous data node. |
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