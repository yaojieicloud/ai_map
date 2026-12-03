# ColumnSelection Class

| ColumnSelection Class | Spotfire 15.1 API Reference |
| --- | --- |
Defines a selection of columns.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.TransformationsColumnSelectionNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [GetColumns](M_Spotfire_Dxp_Data_Transformations_ColumnSelection_GetColumns.md) | Returns the columns in reader matching this selection. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)