# DataLevel Class

| DataLevel Class | Spotfire 15.1 API Reference |
| --- | --- |
A single level in a[DataHierarchy](T_Spotfire_Dxp_Data_DataHierarchy.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataLevelNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public abstract class DataLevel : ISerializable
```

The DataLevel type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataLevel](M_Spotfire_Dxp_Data_DataLevel__ctor.md) | Initializes a new instance of the DataLevel class. Deserialization constructor. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Formatter](P_Spotfire_Dxp_Data_DataLevel_Formatter.md) | Gets the formatter for the level which can be used for format the node values in the level. |
|   | [IsMaterialized](P_Spotfire_Dxp_Data_DataLevel_IsMaterialized.md) | Obsolete.Gets a value indicating whether the level is materialized or not.. |
|   | [Name](P_Spotfire_Dxp_Data_DataLevel_Name.md) | Gets the name of the level. |
|   | [NodeValueType](P_Spotfire_Dxp_Data_DataLevel_NodeValueType.md) | Gets the DataType of the nodes in the level. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataLevel_GetObjectData.md) | Extracts the serialized state of a data level instance. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetNodes](M_Spotfire_Dxp_Data_DataLevel_TryGetNodes.md) | Gets the nodes of this level. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)