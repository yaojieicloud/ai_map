# PanelCollectionAddNew Method (TypeIdentifier)

| PanelCollectionAddNew Method (TypeIdentifier) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new[Panel](T_Spotfire_Dxp_Application_Panel.md)with the specified type identifier.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Panel AddNew( TypeIdentifier typeId )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The panel type identifier.
##### Return Value
Type:[Panel](T_Spotfire_Dxp_Application_Panel.md)The newly created[Panel](T_Spotfire_Dxp_Application_Panel.md), ornullif the type identifier is unsupported.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If thetypeIdis null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PanelCollection Class](T_Spotfire_Dxp_Application_PanelCollection.md)AddNew Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)[Spotfire.Dxp.ApplicationPanelTypeIdentifiers](T_Spotfire_Dxp_Application_PanelTypeIdentifiers.md)