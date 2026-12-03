# ZoomLevelRange Constructor

| ZoomLevelRange Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[ZoomLevelRange](T_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange.md)class.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ZoomLevelRange Class](T_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)