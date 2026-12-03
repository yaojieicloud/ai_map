# VisualTypeId Property

| VisualTypeId Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the type identifier for the visual.

            By setting this property, the visual is converted to the specified type.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public TypeIdentifier TypeId { get; set; }
```

##### Property Value
Type:[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md). Typically one of the[VisualTypeIdentifiers](T_Spotfire_Dxp_Application_Visuals_VisualTypeIdentifiers.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If set tonull. |
| ArgumentException | If set to an invalid visual type identifier. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Visual Class](T_Spotfire_Dxp_Application_Visual.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)