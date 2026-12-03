# PageRenderAsync Method

| PageRenderAsync Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Renders the page asynchronously to a PNG image with the specified settings.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)