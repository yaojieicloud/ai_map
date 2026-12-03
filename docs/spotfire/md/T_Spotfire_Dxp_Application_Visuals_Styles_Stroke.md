# Stroke Class

| Stroke Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents the settings for a line, including its line style and color.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.Visuals.StylesStrokeNamespace:[Spotfire.Dxp.Application.Visuals.Styles](N_Spotfire_Dxp_Application_Visuals_Styles.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(68, 0)] [ImmutableAttribute] public sealed class Stroke : ISerializable, IEquatable<Stroke>
```

The Stroke type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [Stroke](M_Spotfire_Dxp_Application_Visuals_Styles_Stroke__ctor.md) | Initializes a new instance of the Stroke class with default values, i.e. a one pixel wide black line. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Color](P_Spotfire_Dxp_Application_Visuals_Styles_Stroke_Color.md) | Gets the color of the line. |
|   | [ColorLightnessFactor](P_Spotfire_Dxp_Application_Visuals_Styles_Stroke_ColorLightnessFactor.md) | Gets the factor used to blend the color towards black or white. This is only used when ColorType is Default This is linear interpolation where 0 means no blending, and -1 means all black or 1 is all white. |
|   | [ColorType](P_Spotfire_Dxp_Application_Visuals_Styles_Stroke_ColorType.md) | Gets the color type for the line. |
|   | [Style](P_Spotfire_Dxp_Application_Visuals_Styles_Stroke_Style.md) | Gets the line style of the line. |
|   | [Width](P_Spotfire_Dxp_Application_Visuals_Styles_Stroke_Width.md) | Gets the width of the line in pixels. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals(Object)](M_Spotfire_Dxp_Application_Visuals_Styles_Stroke_Equals_1.md) | Determines whether the specified object is equal to the current object.(OverridesObjectEquals(Object).) |
|   | [Equals(Stroke)](M_Spotfire_Dxp_Application_Visuals_Styles_Stroke_Equals.md) | Determines whether the specified Stroke is equal to the current Stroke. |
|   | [GetHashCode](M_Spotfire_Dxp_Application_Visuals_Styles_Stroke_GetHashCode.md) | Serves as the default hash function.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WithColor](M_Spotfire_Dxp_Application_Visuals_Styles_Stroke_WithColor.md) | Creates a new Stroke with the given color. |
|   | [WithDefaultColor](M_Spotfire_Dxp_Application_Visuals_Styles_Stroke_WithDefaultColor.md) | Creates a new Stroke with default color. The color is inherited from the coloring in the visualization or theme. |
|   | [WithDefaultColor(Single)](M_Spotfire_Dxp_Application_Visuals_Styles_Stroke_WithDefaultColor_1.md) | Creates a new Stroke with default color. The color is inherited from the coloring in the visualization or theme. |
|   | [WithStyle](M_Spotfire_Dxp_Application_Visuals_Styles_Stroke_WithStyle.md) | Creates a new Stroke with the given line style. |
|   | [WithWidth](M_Spotfire_Dxp_Application_Visuals_Styles_Stroke_WithWidth.md) | Creates a new Stroke with the given width. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Visuals_Styles_Stroke_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Remarks

---
This type provides functionality to manage the style and color settings of a line.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.Styles Namespace](N_Spotfire_Dxp_Application_Visuals_Styles.md)