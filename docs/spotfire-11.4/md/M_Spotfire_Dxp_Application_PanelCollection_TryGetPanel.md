# PanelCollectionTryGetPanel Method (TypeIdentifier, Panel)

| PanelCollectionTryGetPanel Method (TypeIdentifier, Panel) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the panel with the specified type identifier.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetPanel( TypeIdentifier typeId, out Panel panel )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The panel type identifier.panelType:[Spotfire.Dxp.ApplicationPanel](T_Spotfire_Dxp_Application_Panel.md)The reference to be set.
##### Return Value
Type:Booleantrueif the panel was found, otherwisefalse.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PanelCollection Class](T_Spotfire_Dxp_Application_PanelCollection.md)TryGetPanel Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)[Spotfire.Dxp.ApplicationPanelTypeIdentifiers](T_Spotfire_Dxp_Application_PanelTypeIdentifiers.md)