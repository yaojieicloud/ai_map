# MarkerStyle Class

| MarkerStyle Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents the settings for a marker, including its shape, color and size.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.Visuals.StylesMarkerStyleNamespace:[Spotfire.Dxp.Application.Visuals.Styles](N_Spotfire_Dxp_Application_Visuals_Styles.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(68, 0)] public class MarkerStyle : ISerializable, IEquatable<MarkerStyle>
```

The MarkerStyle type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [MarkerStyle](M_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle__ctor.md) | Initializes a new instance of the MarkerStyle class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Color](P_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_Color.md) | Gets the color of the marker. |
|   | [ColorLightnessFactor](P_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_ColorLightnessFactor.md) | Gets the factor used to blend the color towards black or white. This is only used when ColorType is Default This is linear interpolation where 0 means no blending, and -1 means all black or 1 is all white. |
|   | [ColorType](P_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_ColorType.md) | Gets the color type for the marker. |
|   | [Shape](P_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_Shape.md) | Gets the shape of the marker. |
|   | [Size](P_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_Size.md) | Gets the size of the marker. This is a value in the range 0-100. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals(Object)](M_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_Equals_1.md) | Determines whether the specified object is equal to the current object.(OverridesObjectEquals(Object).) |
|   | [Equals(MarkerStyle)](M_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_Equals.md) | Determines whether the specified MarkerStyle is equal to this instance. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetHashCode](M_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_GetHashCode.md) | Serves as the default hash function.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WithColor](M_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_WithColor.md) | Creates a new MarkerStyle where the Color is set to the specified value. |
|   | [WithDefaultColor](M_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_WithDefaultColor.md) | Creates a new marker style with default color. The color is inherited from the coloring in the visualization or theme. |
|   | [WithDefaultColor(Single)](M_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_WithDefaultColor_1.md) | Creates a new marker style with default color and specified color transform value. The color is inherited from the coloring in the visualization or theme. |
|   | [WithShape](M_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_WithShape.md) | Creates a new MarkerStyle where the Shape is set to the specified value. |
|   | [WithSize](M_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_WithSize.md) | Creates a new MarkerStyle where the Size is set to the specified value. Allowed values are 0-100. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.Styles Namespace](N_Spotfire_Dxp_Application_Visuals_Styles.md)