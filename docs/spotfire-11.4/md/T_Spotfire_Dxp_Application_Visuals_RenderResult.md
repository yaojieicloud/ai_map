# RenderResult Class

| RenderResult Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Represents the result from[RenderAsync(RenderResultSettings, VisualRenderSettings, CancellationToken)](M_Spotfire_Dxp_Application_Visual_RenderAsync.md)or[RenderAsync(RenderResultSettings, PageRenderSettings, CancellationToken)](M_Spotfire_Dxp_Application_Page_RenderAsync.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsRenderResultNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)