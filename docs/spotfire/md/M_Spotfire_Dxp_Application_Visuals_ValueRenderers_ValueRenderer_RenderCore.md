# ValueRendererRenderCore Method

| ValueRendererRenderCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Renders a data value using specific render settings.
Override this method to create a custom renderer.
Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ValueRenderer Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)