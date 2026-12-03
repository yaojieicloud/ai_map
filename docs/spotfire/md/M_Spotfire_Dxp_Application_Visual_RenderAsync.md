# VisualRenderAsync Method

| VisualRenderAsync Method | Spotfire 15.1 API Reference |
| --- | --- |
Renders the visual asynchronously to a PNG image with the specified settings.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Task<RenderResult> RenderAsync( RenderResultSettings resultSettings, VisualRenderSettings visualSettings, CancellationToken cancellationToken )
```

##### Parameters
resultSettingsType:[Spotfire.Dxp.Application.VisualsRenderResultSettings](T_Spotfire_Dxp_Application_Visuals_RenderResultSettings.md)The result settings.visualSettingsType:[Spotfire.Dxp.Application.VisualsVisualRenderSettings](T_Spotfire_Dxp_Application_Visuals_VisualRenderSettings.md)The visual settings.cancellationTokenType:System.ThreadingCancellationTokenThe cancellation token.
##### Return Value
Type:Task[RenderResult](T_Spotfire_Dxp_Application_Visuals_RenderResult.md)The started rendering task.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| OperationCanceledException | Will be thrown if the cancellation token is already canceled when this method is called. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Visual Class](T_Spotfire_Dxp_Application_Visual.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)