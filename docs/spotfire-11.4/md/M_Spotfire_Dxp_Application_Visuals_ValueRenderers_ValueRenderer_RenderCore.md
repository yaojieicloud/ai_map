# ValueRendererRenderCore Method

| ValueRendererRenderCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Renders a data value using specific render settings.
Override this method to create a custom renderer.
Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected abstract void RenderCore( ValueRendererSettings rendererSettings, ValueRendererArgs args, ValueRendererResult renderingResult )
```

##### Parameters
rendererSettingsType:[Spotfire.Dxp.Application.Visuals.ValueRenderersValueRendererSettings](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererSettings.md)Renderer settings.argsType:[Spotfire.Dxp.Application.Visuals.ValueRenderersValueRendererArgs](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererArgs.md)Arguments specifying the value to render, and

            constraints on how to render the value (width and height).renderingResultType:[Spotfire.Dxp.Application.Visuals.ValueRenderersValueRendererResult](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererResult.md)The renderer result to fill.
## Remarks

---
Currently only valid data values are passed with theargsobject.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ValueRenderer Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)