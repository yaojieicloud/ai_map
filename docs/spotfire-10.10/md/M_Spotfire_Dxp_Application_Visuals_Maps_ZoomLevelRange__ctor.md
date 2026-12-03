# ZoomLevelRange Constructor

| ZoomLevelRange Constructor | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[ZoomLevelRange](T_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange.md)class.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ZoomLevelRange( Nullable<int> start, Nullable<int> end )
```

##### Parameters
startType:SystemNullableInt32The starting (farthest) zoom level, ornullif not limited to a starting zoom level.endType:SystemNullableInt32The ending (nearest) zoom level, ornullif not limited to an ending zoom level.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if any ofstartorendis negative. |
| ArgumentException | Thrown ifstartis greater thanend. |
| ArgumentException | Thrown ifstartis less than 0 orendis greater than 18. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ZoomLevelRange Class](T_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)