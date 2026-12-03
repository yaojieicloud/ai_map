# ZoomLevelRange Constructor

| ZoomLevelRange Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[ZoomLevelRange](T_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange.md)class.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ZoomLevelRange Class](T_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)