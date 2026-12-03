# WmsSublayerCollectionAddNew Method

| WmsSublayerCollectionAddNew Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new sublayer to this collection.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WmsSublayerCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_WmsSublayerCollection.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)