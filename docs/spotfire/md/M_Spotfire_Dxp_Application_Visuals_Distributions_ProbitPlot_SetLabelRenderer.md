# ProbitPlotSetLabelRenderer Method

| ProbitPlotSetLabelRenderer Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the label renderer.Namespace:[Spotfire.Dxp.Application.Visuals.Distributions](N_Spotfire_Dxp_Application_Visuals_Distributions.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ValueRendererSettings SetLabelRenderer( TypeIdentifier typeId )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type id of the renderer.
##### Return Value
Type:[ValueRendererSettings](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererSettings.md)The label renderer settings associated with the type id.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Throws ArgumentNullException iftypeIdis null. |
| ArgumentException | Thrown iftypeIdis not a type identifier for a registered ValueRenderer. |

## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[ProbitPlot Class](T_Spotfire_Dxp_Application_Visuals_Distributions_ProbitPlot.md)[Spotfire.Dxp.Application.Visuals.Distributions Namespace](N_Spotfire_Dxp_Application_Visuals_Distributions.md)