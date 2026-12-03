# VirtualValueRendererSettingsSetValueRenderer Method

| VirtualValueRendererSettingsSetValueRenderer Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the label renderer.Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public ValueRendererSettings SetValueRenderer( TypeIdentifier typeId )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type id of the ValueRenderer to use.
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualValueRendererSettings Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_VirtualValueRendererSettings.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)