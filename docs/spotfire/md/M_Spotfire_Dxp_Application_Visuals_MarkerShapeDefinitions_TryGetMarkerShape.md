# MarkerShapeDefinitionsTryGetMarkerShape Method

| MarkerShapeDefinitionsTryGetMarkerShape Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get a marker shape that can be used to configure visualization from a see[CustomShape](T_Spotfire_Dxp_Application_Visuals_Shapes_CustomShape.md)object.

            If the specified custom shape has not already been embedded, this method will return false.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetMarkerShape( CustomShape shape, out MarkerShape markerShape )
```

##### Parameters
shapeType:[Spotfire.Dxp.Application.Visuals.ShapesCustomShape](T_Spotfire_Dxp_Application_Visuals_Shapes_CustomShape.md)The custom shape to get a[MarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)for.markerShapeType:[Spotfire.Dxp.Application.VisualsMarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)The resulting marker shape if the shape has already been embedded, otherwise null.
##### Return Value
Type:BooleanTrue if the given marker shape has already been embedded in the document.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[MarkerShapeDefinitions Class](T_Spotfire_Dxp_Application_Visuals_MarkerShapeDefinitions.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)