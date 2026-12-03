# CustomVisualRenderCore Method

| CustomVisualRenderCore Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Override to render the visual. This is used when

            printing and exporting an image.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will not work on Linux. Please use a CustomVisualView to render your visualization instead.")] protected virtual void RenderCore( RenderArgs renderArgs )
```

##### Parameters
renderArgsType:[Spotfire.Dxp.Application.ExtensionRenderArgs](T_Spotfire_Dxp_Application_Extension_RenderArgs.md)Rendering arguments.
## Remarks

---
The default implementation does nothing.
## Version Information

---

##### 
Supported in: 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5
## See Also

---

##### Reference
[CustomVisual Class](T_Spotfire_Dxp_Application_Extension_CustomVisual.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)