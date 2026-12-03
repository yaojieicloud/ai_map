# ScaleBaseIndexedMaximumNumberOfTicks Property

| ScaleBaseIndexedMaximumNumberOfTicks Property | Spotfire 15.1 API Reference |
| --- | --- |
Controls maximum number of ticks for dual scales. Use a[ScaleDock](T_Spotfire_Dxp_Application_Visuals_ScaleDock.md)value to specify which scale to access.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IndexedInt IndexedMaximumNumberOfTicks { get; }
```

##### Property Value
Type:[IndexedInt](T_Spotfire_Dxp_Application_Visuals_IndexedInt.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the scale axis configuration does not support multiple scales. Indexed properties are only used for multiple scales. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScaleBase Class](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)