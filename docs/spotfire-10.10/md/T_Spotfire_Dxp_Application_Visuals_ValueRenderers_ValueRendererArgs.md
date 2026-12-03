# ValueRendererArgs Class

| ValueRendererArgs Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Renderer settings used by a[ValueRenderer](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer.md)when rendering a data value.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.Visuals.ValueRenderersValueRendererArgsNamespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class ValueRendererArgs : IEquatable<ValueRendererArgs>
```

The ValueRendererArgs type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataValue](P_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererArgs_DataValue.md) | Gets the data value. |
|   | [DataValueProperties](P_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererArgs_DataValueProperties.md) | Gets the properties of the data value. |
|   | [FormattedValue](P_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererArgs_FormattedValue.md) | Gets the formatted data value. |
|   | [Height](P_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererArgs_Height.md) | Gets the height in pixels. |
|   | [PixelRatio](P_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererArgs_PixelRatio.md) | Gets the size factor between logical and physical pixels. The Width, Height and Size properties of this class are all in logical pixels. If the result is a bitmap, the Width and Height propertes should be multiplied by PixelRatio to provide an image with suitable resolution. |
|   | [Size](P_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererArgs_Size.md) | Gets the size in pixels. |
|   | [Width](P_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererArgs_Width.md) | Gets the width in pixels. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals(Object)](M_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererArgs_Equals_1.md) | Determines whether the specified Object is equal to the current Object.(OverridesObjectEquals(Object).) |
|   | [Equals(ValueRendererArgs)](M_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererArgs_Equals.md) | Indicates whether the current object is equal to another object of the same type. |
|   | [GetHashCode](M_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererArgs_GetHashCode.md) | Serves as a hash function for a particular type.(OverridesObjectGetHashCode.) |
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
[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)