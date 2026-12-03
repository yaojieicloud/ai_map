# RenderResult Class

| RenderResult Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents the result from[RenderAsync(RenderResultSettings, VisualRenderSettings, CancellationToken)](M_Spotfire_Dxp_Application_Visual_RenderAsync.md)or[RenderAsync(RenderResultSettings, PageRenderSettings, CancellationToken)](M_Spotfire_Dxp_Application_Page_RenderAsync.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsRenderResultNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | [AsImage](M_Spotfire_Dxp_Application_Visuals_RenderResult_AsImage.md) | Creates an image from the result. Returns null if IsValid is false. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WriteTo](M_Spotfire_Dxp_Application_Visuals_RenderResult_WriteTo.md) | Writes the PNG data to the specified outputStream. If IsValid is false, nothing is done. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)