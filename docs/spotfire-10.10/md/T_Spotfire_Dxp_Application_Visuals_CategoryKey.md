# CategoryKey Class

| CategoryKey Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Class representing a category on an axis.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsCategoryKeyNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)