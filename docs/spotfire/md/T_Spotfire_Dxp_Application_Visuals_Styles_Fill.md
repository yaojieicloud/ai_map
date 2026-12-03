# Fill Class

| Fill Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents setting for how to fill an area when its is drawn.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.Visuals.StylesFillNamespace:[Spotfire.Dxp.Application.Visuals.Styles](N_Spotfire_Dxp_Application_Visuals_Styles.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(68, 0)] [ImmutableAttribute] public sealed class Fill : ISerializable, IEquatable<Fill>
```

The Fill type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [Fill](M_Spotfire_Dxp_Application_Visuals_Styles_Fill__ctor.md) | Initializes a new instance of the Fill class with default values. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Color](P_Spotfire_Dxp_Application_Visuals_Styles_Fill_Color.md) | Gets the color. |
|   | [ColorLightnessFactor](P_Spotfire_Dxp_Application_Visuals_Styles_Fill_ColorLightnessFactor.md) | Gets the factor used to blend the color towards black or white. This is only used when ColorType is Default This is linear interpolation where 0 means no blending, and -1 means all black or 1 is all white. |
|   | [ColorType](P_Spotfire_Dxp_Application_Visuals_Styles_Fill_ColorType.md) | Gets the color type. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals(Object)](M_Spotfire_Dxp_Application_Visuals_Styles_Fill_Equals_1.md) | Determines whether the specified object is equal to the current object.(OverridesObjectEquals(Object).) |
|   | [Equals(Fill)](M_Spotfire_Dxp_Application_Visuals_Styles_Fill_Equals.md) | Determines whether the specified Fill is equal to the current Fill. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WithColor](M_Spotfire_Dxp_Application_Visuals_Styles_Fill_WithColor.md) | Creates a new Fill with the specified color. |
|   | [WithDefaultColor](M_Spotfire_Dxp_Application_Visuals_Styles_Fill_WithDefaultColor.md) | Creates a new Fill with default color. The color is inherited from the coloring in the visualization or theme. |
|   | [WithDefaultColor(Single)](M_Spotfire_Dxp_Application_Visuals_Styles_Fill_WithDefaultColor_1.md) | Creates a new Fill with default color. The color is inherited from the coloring in the visualization or theme. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Visuals_Styles_Fill_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.Styles Namespace](N_Spotfire_Dxp_Application_Visuals_Styles.md)