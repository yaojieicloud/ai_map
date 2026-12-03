# WmsSublayerCollectionAddNew Method

| WmsSublayerCollectionAddNew Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new sublayer to this collection.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public WmsSublayer AddNew( string name, string styleName )
```

##### Parameters
nameType:SystemStringThe sublayer name.styleNameType:SystemStringThe sublayer style name.
##### Return Value
Type:[WmsSublayer](T_Spotfire_Dxp_Application_Visuals_Maps_WmsSublayer.md)The newly created sublayer.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifnameisnull. |
| ArgumentNullException | Thrown ifstyleNameisnull. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WmsSublayerCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_WmsSublayerCollection.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)