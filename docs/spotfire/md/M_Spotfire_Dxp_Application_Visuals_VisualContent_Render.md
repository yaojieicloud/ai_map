# VisualContentRender Method

| VisualContentRender Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Renders the visual to the specified graphics context.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will not work on Linux. Please use Visual.RenderAsync(RenderResultSettings, VisualRenderSettings, CancellationToken) instead.")] public void Render( Graphics graphics, Rectangle bounds )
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
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[VisualContent Class](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)