# PanelCollectionTryGetPanel Method (TypeIdentifier, Panel)

| PanelCollectionTryGetPanel Method (TypeIdentifier, Panel) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get the panel with the specified type identifier.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PanelCollection Class](T_Spotfire_Dxp_Application_PanelCollection.md)TryGetPanel Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)[Spotfire.Dxp.ApplicationPanelTypeIdentifiers](T_Spotfire_Dxp_Application_PanelTypeIdentifiers.md)