# VisualTypeId Property

| VisualTypeId Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the type identifier for the visual.

            By setting this property, the visual is converted to the specified type.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Visual Class](T_Spotfire_Dxp_Application_Visual.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)