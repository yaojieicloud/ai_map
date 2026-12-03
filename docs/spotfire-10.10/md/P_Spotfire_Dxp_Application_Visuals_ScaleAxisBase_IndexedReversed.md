# ScaleAxisBaseIndexedReversed Property

| ScaleAxisBaseIndexedReversed Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Reverses the axis for individual scales. The returned indexedBool can 

            be used to set and get reverse for individual scales.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IndexedBool IndexedReversed { get; }
```

##### Property Value
Type:[IndexedBool](T_Spotfire_Dxp_Application_Visuals_IndexedBool.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the scale axis configuration does not support multiple scales. Indexed properties are only used for multiple scales. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ScaleAxisBase Class](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)