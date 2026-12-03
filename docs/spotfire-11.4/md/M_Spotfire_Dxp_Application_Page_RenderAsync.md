# PageRenderAsync Method

| PageRenderAsync Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Renders the page asynchronously to a PNG image with the specified settings.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)