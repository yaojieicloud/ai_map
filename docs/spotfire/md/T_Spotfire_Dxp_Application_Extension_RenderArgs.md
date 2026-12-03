# RenderArgs Class

| RenderArgs Class | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Encapsulates the arguments to the[RenderCore(RenderArgs)](M_Spotfire_Dxp_Application_Extension_CustomVisual_RenderCore.md)method.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionRenderArgsNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will not work on Linux.")] public sealed class RenderArgs
```

The RenderArgs type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Bounds](P_Spotfire_Dxp_Application_Extension_RenderArgs_Bounds.md) | Gets the rectangle to render to. Note that X and Y can be non-zero and the size can be different from the current visible size. |
|   | [Graphics](P_Spotfire_Dxp_Application_Extension_RenderArgs_Graphics.md) | Obsolete.Gets the graphics to render to. |
|   | [RenderHint](P_Spotfire_Dxp_Application_Extension_RenderArgs_RenderHint.md) | Gets the render hint. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)