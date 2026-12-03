# SortRule Class

| SortRule Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A sort rule describes the property to sort by, and whether the sort order should be Ascending or Descending.A list of sort rules is used by the[PivotTransformation](T_Spotfire_Dxp_Data_Transformations_PivotTransformation.md)to rearrange the order of columns.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.TransformationsSortRuleNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Transformations_SortRule_GetObjectData.md) | ISerializable implementation. |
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
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)