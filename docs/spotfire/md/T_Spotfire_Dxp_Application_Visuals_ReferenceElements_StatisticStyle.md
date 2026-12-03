# StatisticStyle Class

| StatisticStyle Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents the style settings for statistics in the context of a[ReferenceStatisticLayer](T_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceStatisticLayer.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.Visuals.ReferenceElementsStatisticStyleNamespace:[Spotfire.Dxp.Application.Visuals.ReferenceElements](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(70, 0)] public sealed class StatisticStyle : ISerializable, IEquatable<StatisticStyle>
```

The StatisticStyle type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [StatisticStyle](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle__ctor.md) | Initializes a new instance of the StatisticStyle class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Color](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_Color.md) | Gets the color of the line. |
|   | [ColorLightnessFactor](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_ColorLightnessFactor.md) | Gets the factor used to blend the color towards black or white. This is only used when ColorType is Default This is linear interpolation where 0 means no blending, and -1 means all black or 1 is all white. |
|   | [ColorType](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_ColorType.md) | Gets the color type for the line. |
|   | [DisplayNameGranularity](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_DisplayNameGranularity.md) | Gets a value indicating whether the display name should be shown for first category or all categories, when it is shown. |
|   | [HorizontalAlignment](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_HorizontalAlignment.md) | Gets the horizontal alignment. |
|   | [ShowDisplayName](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_ShowDisplayName.md) | Gets a value indicating whether the display name should be shown. |
|   | [TextDirection](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_TextDirection.md) | Gets the text orientation. |
|   | [VerticalAlignment](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_VerticalAlignment.md) | Gets the vertical alignment. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals(Object)](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_Equals_1.md) | Determines whether the specified object is equal to the current object.(OverridesObjectEquals(Object).) |
|   | [Equals(StatisticStyle)](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_Equals.md) | Determines whether the specified otherStatisticStyle is equal to this instance. |
|   | [GetHashCode](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_GetHashCode.md) | Serves as the default hash function.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WithColor](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_WithColor.md) | Creates a new Stroke with the given color. |
|   | [WithDefaultColor](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_WithDefaultColor.md) | Creates a new Stroke with default color. The color is inherited from the coloring in the visualization or theme. |
|   | [WithDefaultColor(Single)](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_WithDefaultColor_1.md) | Creates a new Stroke with default color. The color is inherited from the coloring in the visualization or theme. |
|   | [WithDisplayName](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_WithDisplayName.md) | Creates a StatisticStyle where the DisplayNameGranularity property is set to the specified value and ShowDisplayName is true. |
|   | [WithoutDisplayName](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_WithoutDisplayName.md) | Creates a StatisticStyle where the ShowDisplayName property is set to false. |
|   | [WithTextAlign](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_WithTextAlign.md) | Creates a StatisticStyle where the HorizontalAlignment property is set to the specified value. |
|   | [WithTextDirection](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_WithTextDirection.md) | Creates a StatisticStyle where the TextDirection property is set to the specified value. |
|   | [WithVerticalAlign](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_WithVerticalAlign.md) | Creates a StatisticStyle where the VerticalAlignment property is set to the specified value. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ReferenceElements Namespace](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)