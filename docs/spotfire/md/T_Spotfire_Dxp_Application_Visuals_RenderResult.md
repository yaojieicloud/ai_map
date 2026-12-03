# RenderResult Class

| RenderResult Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents the result from[RenderAsync(RenderResultSettings, VisualRenderSettings, CancellationToken)](M_Spotfire_Dxp_Application_Visual_RenderAsync.md)or[RenderAsync(RenderResultSettings, PageRenderSettings, CancellationToken)](M_Spotfire_Dxp_Application_Page_RenderAsync.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsRenderResultNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class RenderResult
```

The RenderResult type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [IsValid](P_Spotfire_Dxp_Application_Visuals_RenderResult_IsValid.md) | Gets a value indicating whether the result contains a valid image. If the rendering has been canceled or failed, this property will be false. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AsImage](M_Spotfire_Dxp_Application_Visuals_RenderResult_AsImage.md) | Obsolete.Creates an image from the result. Returns null if IsValid is false. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WriteTo](M_Spotfire_Dxp_Application_Visuals_RenderResult_WriteTo.md) | Writes the PNG data to the specified outputStream. If IsValid is false, nothing is done. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)