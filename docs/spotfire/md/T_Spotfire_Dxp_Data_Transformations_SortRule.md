# SortRule Class

| SortRule Class | Spotfire 15.1 API Reference |
| --- | --- |
A sort rule describes the property to sort by, and whether the sort order should be Ascending or Descending.A list of sort rules is used by the[PivotTransformation](T_Spotfire_Dxp_Data_Transformations_PivotTransformation.md)to rearrange the order of columns.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.TransformationsSortRuleNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class SortRule : ISerializable
```

The SortRule type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [SortRule](M_Spotfire_Dxp_Data_Transformations_SortRule__ctor.md) | A sort rule is the name of the property, together with the SortOrder to use. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Order](P_Spotfire_Dxp_Data_Transformations_SortRule_Order.md) | SortOrder to use. |
|   | [Property](P_Spotfire_Dxp_Data_Transformations_SortRule_Property.md) | Name of property to base sorting on. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Transformations_SortRule_GetObjectData.md) | ISerializable implementation. |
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
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)