# ColorInfo Structure

| ColorInfo Structure | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a color with three bytes for the r,g,b components and a float for alpha.Namespace:[Spotfire.Dxp.Framework.Styles](N_Spotfire_Dxp_Framework_Styles.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(17, 0)] [JsonObjectAttribute] public struct ColorInfo : ISerializable, IEquatable<ColorInfo>
```

The ColorInfo type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColorInfo(Int32)](M_Spotfire_Dxp_Framework_Styles_ColorInfo__ctor_3.md) | Initializes a new instance of the ColorInfo struct from an integer value. |
|   | [ColorInfo(ColorInfo, Single)](M_Spotfire_Dxp_Framework_Styles_ColorInfo__ctor.md) | Initializes a new instance of the ColorInfo struct using another one as source but with a new alpha. Clamps the alpha to [0, 1]. |
|   | [ColorInfo(Int32, Int32, Int32)](M_Spotfire_Dxp_Framework_Styles_ColorInfo__ctor_4.md) | Initializes a new instance of the ColorInfo struct. Clamps the color components to the range [0, 255] and sets alpha to 1. |
|   | [ColorInfo(Byte, Byte, Byte, Byte)](M_Spotfire_Dxp_Framework_Styles_ColorInfo__ctor_1.md) | Initializes a new instance of the ColorInfo struct. |
|   | [ColorInfo(Byte, Byte, Byte, Single)](M_Spotfire_Dxp_Framework_Styles_ColorInfo__ctor_2.md) | Initializes a new instance of the ColorInfo struct. Clamps the alpha to [0, 1]. |
|   | [ColorInfo(Int32, Int32, Int32, Single)](M_Spotfire_Dxp_Framework_Styles_ColorInfo__ctor_5.md) | Initializes a new instance of the ColorInfo struct. Clamps the color components to the range [0, 255] and alpha to [0, 1]. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [A](P_Spotfire_Dxp_Framework_Styles_ColorInfo_A.md) | Gets the alpha value of this color. |
|   | [B](P_Spotfire_Dxp_Framework_Styles_ColorInfo_B.md) | Gets the blue value of this color. |
|   | [G](P_Spotfire_Dxp_Framework_Styles_ColorInfo_G.md) | Gets the green value of this color. |
|   | [IsOpaque](P_Spotfire_Dxp_Framework_Styles_ColorInfo_IsOpaque.md) | Gets a value indicating whether this instance is completely opaque. |
|   | [IsTransparent](P_Spotfire_Dxp_Framework_Styles_ColorInfo_IsTransparent.md) | Gets a value indicating whether this instance is completely transparent. |
|   | [R](P_Spotfire_Dxp_Framework_Styles_ColorInfo_R.md) | Gets the red value of this color. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals(Object)](M_Spotfire_Dxp_Framework_Styles_ColorInfo_Equals_1.md) | Indicates whether this instance and a specified object are equal.(OverridesValueTypeEquals(Object).) |
|   | [Equals(ColorInfo)](M_Spotfire_Dxp_Framework_Styles_ColorInfo_Equals.md) | Indicates whether the current object is equal to another object of the same type. |
|   | [GetHashCode](M_Spotfire_Dxp_Framework_Styles_ColorInfo_GetHashCode.md) | Returns the hash code for this instance.(OverridesValueTypeGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ToArgb](M_Spotfire_Dxp_Framework_Styles_ColorInfo_ToArgb.md) | Converts this color to an integer. |
|   | [ToString](M_Spotfire_Dxp_Framework_Styles_ColorInfo_ToString.md) | Returns the fully qualified type name of this instance.(OverridesValueTypeToString.) |
Top
## Operators

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equality](M_Spotfire_Dxp_Framework_Styles_ColorInfo_op_Equality.md) | Compares two ColorInfo structures for equality. |
|   | [Inequality](M_Spotfire_Dxp_Framework_Styles_ColorInfo_op_Inequality.md) | Compares two ColorInfo structures for inequality. |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [Transparent](F_Spotfire_Dxp_Framework_Styles_ColorInfo_Transparent.md) | Transparent color. Has all components set to zero (transparent black). Note that this is different from System.Drawing.Color.Transparent which is transparent white. |
Top
## Extension Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ToColor](M_Spotfire_Dxp_Framework_Styles_DrawingStyleExtensions_ToColor.md) | Creates a font from current settings.(Defined by[DrawingStyleExtensions](T_Spotfire_Dxp_Framework_Styles_DrawingStyleExtensions.md).) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Framework_Styles_ColorInfo_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Styles Namespace](N_Spotfire_Dxp_Framework_Styles.md)