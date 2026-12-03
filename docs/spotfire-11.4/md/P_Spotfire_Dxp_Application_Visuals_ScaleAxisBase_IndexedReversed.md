# ScaleAxisBaseIndexedReversed Property

| ScaleAxisBaseIndexedReversed Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Reverses the axis for individual scales. The returned indexedBool can 

            be used to set and get reverse for individual scales.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ScaleAxisBase Class](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)