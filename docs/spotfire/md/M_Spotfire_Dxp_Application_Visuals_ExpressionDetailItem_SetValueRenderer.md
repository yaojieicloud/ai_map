# ExpressionDetailItemSetValueRenderer Method

| ExpressionDetailItemSetValueRenderer Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the renderer for the detail (tooltip) item.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ValueRendererSettings SetValueRenderer( TypeIdentifier typeId )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type id of the renderer to use.
##### Return Value
Type:[ValueRendererSettings](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererSettings.md)The renderer settings associated with the type id.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Throws ArgumentNullException iftypeIdis null. |
| ArgumentException | Thrown iftypeIdis not a type identifier for a registered ValueRenderer. |

## Examples

---
The following example snippet shows how to set the renderer for the expressionDetailItem to the geometry renderer.C#
```csharp
GeometryRendererSettings geometryRendererSettings = (GeometryRendererSettings)expressionDetailItem.SetRenderer(ValueRendererTypeIdentifiers.GeometryRenderer); geometryRendererSettings.BorderColor = Color.Red;
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ExpressionDetailItem Class](T_Spotfire_Dxp_Application_Visuals_ExpressionDetailItem.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)