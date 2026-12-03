# BorderRadius Structure

| BorderRadius Structure | Spotfire 15.1 API Reference |
| --- | --- |
Represents border radius for a corner in a box.Namespace:[Spotfire.Dxp.Framework.Styles](N_Spotfire_Dxp_Framework_Styles.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(15, 0)] public struct BorderRadius : IEquatable<BorderRadius>
```

The BorderRadius type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [BorderRadius(Int32)](M_Spotfire_Dxp_Framework_Styles_BorderRadius__ctor.md) | Initializes a new instance of the BorderRadius struct. X and Y radius are the same. |
|   | [BorderRadius(Int32, Int32)](M_Spotfire_Dxp_Framework_Styles_BorderRadius__ctor_1.md) | Initializes a new instance of the BorderRadius struct. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [X](P_Spotfire_Dxp_Framework_Styles_BorderRadius_X.md) | Gets the X radius. |
|   | [Y](P_Spotfire_Dxp_Framework_Styles_BorderRadius_Y.md) | Gets the Y radius. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals](M_Spotfire_Dxp_Framework_Styles_BorderRadius_Equals.md) | Indicates whether this instance and a specified object are equal.(OverridesValueTypeEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Framework_Styles_BorderRadius_GetHashCode.md) | Returns the hash code for this instance.(OverridesValueTypeGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ToString](M_Spotfire_Dxp_Framework_Styles_BorderRadius_ToString.md) | Returns the fully qualified type name of this instance.(OverridesValueTypeToString.) |
Top
## Operators

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equality](M_Spotfire_Dxp_Framework_Styles_BorderRadius_op_Equality.md) | Compares two BorderRadius structures for equality. |
|   | [Inequality](M_Spotfire_Dxp_Framework_Styles_BorderRadius_op_Inequality.md) | Compares two BorderRadius structures for inequality. |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [Zero](F_Spotfire_Dxp_Framework_Styles_BorderRadius_Zero.md) | The zero border radius, that is, a corner that is not rounded at all. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | IEquatableBorderRadiusEquals | Indicates whether the current object is equal to another object of the same type. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Styles Namespace](N_Spotfire_Dxp_Framework_Styles.md)