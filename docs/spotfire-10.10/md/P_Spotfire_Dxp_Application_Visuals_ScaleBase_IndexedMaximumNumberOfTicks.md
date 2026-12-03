# ScaleBaseIndexedMaximumNumberOfTicks Property

| ScaleBaseIndexedMaximumNumberOfTicks Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Controls maximum number of ticks for dual scales. Use a[ScaleDock](T_Spotfire_Dxp_Application_Visuals_ScaleDock.md)value to specify which scale to access.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9
## See Also

---

##### Reference
[ScaleBase Class](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)