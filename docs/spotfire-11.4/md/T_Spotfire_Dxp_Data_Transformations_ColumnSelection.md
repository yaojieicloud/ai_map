# ColumnSelection Class

| ColumnSelection Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Defines a selection of columns.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.TransformationsColumnSelectionNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public sealed class ColumnSelection : ISerializable
```

The ColumnSelection type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnSelection(String)](M_Spotfire_Dxp_Data_Transformations_ColumnSelection__ctor_1.md) | Defines the selection by a column search expression. |
|   | [ColumnSelection(IEnumerableDataColumnSignature)](M_Spotfire_Dxp_Data_Transformations_ColumnSelection__ctor.md) | Defines the selection as a fixed set of columns. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataColumnSignatures](P_Spotfire_Dxp_Data_Transformations_ColumnSelection_DataColumnSignatures.md) | Gets the signatures. |
|   | [Expression](P_Spotfire_Dxp_Data_Transformations_ColumnSelection_Expression.md) | Gets the expression that selects columns. Returns string.empty if no expression is set. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetColumns](M_Spotfire_Dxp_Data_Transformations_ColumnSelection_GetColumns.md) | Returns the columns in reader matching this selection. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_Transformations_ColumnSelection_System_Runtime_Serialization_ISerializable_GetObjectData.md) | ISerializable implementation. |
Top
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)