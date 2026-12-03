# WmsSublayerCollectionAddNew Method

| WmsSublayerCollectionAddNew Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new sublayer to this collection.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WmsSublayerCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_WmsSublayerCollection.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)