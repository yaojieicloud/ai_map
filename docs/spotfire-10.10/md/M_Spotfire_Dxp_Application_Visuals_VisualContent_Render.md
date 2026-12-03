# VisualContentRender Method

| VisualContentRender Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Renders the visual to the specified graphics context.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Visual.RenderAsync(RenderResultSettings, VisualRenderSettings, CancellationToken) instead.")] public void Render( Graphics graphics, Rectangle bounds )
```

##### Parameters
graphicsType:System.DrawingGraphicsThe graphics context.boundsType:System.DrawingRectangleThe rectangle to render to.
## Examples

---
The following example shows how to render a visual to a png file.C#
```csharp
Visual visual = ...; using (Bitmap image = new Bitmap(1024, 768)) { using (Graphics g = Graphics.FromImage(image)) { visual.Render(g, new Rectangle(0, 0, image.Width, image.Height)); } image.Save("C:\\image.png"); }
```

## Version Information

---

##### 
Supported in: 7.11Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12
## See Also

---

##### Reference
[VisualContent Class](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)