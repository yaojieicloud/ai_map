# CustomVisualRenderCore Method

| CustomVisualRenderCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override to render the visual. This is used when

            printing and exporting an image.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual void RenderCore( RenderArgs renderArgs )
```

##### Parameters
renderArgsType:[Spotfire.Dxp.Application.ExtensionRenderArgs](T_Spotfire_Dxp_Application_Extension_RenderArgs.md)Rendering arguments.
## Remarks

---
The default implementation does nothing.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomVisual Class](T_Spotfire_Dxp_Application_Extension_CustomVisual.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)