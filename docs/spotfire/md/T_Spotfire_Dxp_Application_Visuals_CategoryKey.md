# CategoryKey Class

| CategoryKey Class | Spotfire 15.1 API Reference |
| --- | --- |
Class representing a category on an axis.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsCategoryKeyNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] [ImmutableAttribute] public sealed class CategoryKey : ISerializable, IComparable<CategoryKey>
```

The CategoryKey type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CategoryKey](M_Spotfire_Dxp_Application_Visuals_CategoryKey__ctor.md) | Initializes a new instance of the CategoryKey class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CompareTo](M_Spotfire_Dxp_Application_Visuals_CategoryKey_CompareTo.md) | Compares the current object with another object of the same type. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Visuals_CategoryKey_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Remarks

---
This class is primarily used when mapping categories to aestetic attributes like color and shape.
Since categorical axes are hierarchical, a CategoryKey is made from the values of each level in the hierarchy. For instance, if an axis has an expression that nests an integer column within a string column, a category key would be defined by a string value and an integer.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)