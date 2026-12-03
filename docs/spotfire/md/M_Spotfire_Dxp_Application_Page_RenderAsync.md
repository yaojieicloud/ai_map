# PageRenderAsync Method

| PageRenderAsync Method | Spotfire 15.1 API Reference |
| --- | --- |
Renders the page asynchronously to a PNG image with the specified settings.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Task<RenderResult> RenderAsync( RenderResultSettings resultSettings, PageRenderSettings pageSettings, CancellationToken cancellationToken )
```

##### Parameters
resultSettingsType:[Spotfire.Dxp.Application.VisualsRenderResultSettings](T_Spotfire_Dxp_Application_Visuals_RenderResultSettings.md)The result render settings.pageSettingsType:[Spotfire.Dxp.Application.VisualsPageRenderSettings](T_Spotfire_Dxp_Application_Visuals_PageRenderSettings.md)The page render settings.cancellationTokenType:System.ThreadingCancellationTokenThe cancellation token.
##### Return Value
Type:Task[RenderResult](T_Spotfire_Dxp_Application_Visuals_RenderResult.md)The started rendering task.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| OperationCanceledException | Will be thrown if the cancellation token is already already canceled when this method is called. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)