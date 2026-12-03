# MarkerShapeDefinitionsEmbed Method

| MarkerShapeDefinitionsEmbed Method | Spotfire 15.1 API Reference |
| --- | --- |
Embeds a custom shape in the document, and returns a[MarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)object that can be used

            to configure visualizations. If the specified shape is already embedded, a corresponding marker shape object is returned.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public MarkerShape Embed( CustomShape shape )
```

##### Parameters
shapeType:[Spotfire.Dxp.Application.Visuals.ShapesCustomShape](T_Spotfire_Dxp_Application_Visuals_Shapes_CustomShape.md)The shape to embed.
##### Return Value
Type:[MarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)A marker shape object that can be used when configuring visualizations.
## Remarks

---
This method will also update any embedded shapes that come from another shape collection

            with same id as the collection the supplied shape comes from. This is because only one version of

            a shape collection can be used in the document.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[MarkerShapeDefinitions Class](T_Spotfire_Dxp_Application_Visuals_MarkerShapeDefinitions.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)