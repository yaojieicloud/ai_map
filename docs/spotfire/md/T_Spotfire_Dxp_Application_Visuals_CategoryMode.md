# CategoryMode Enumeration

| CategoryMode Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Enumeration controlling how a categorical axis responds to filtering.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[PersistenceVersionAttribute(8, 0)] public enum CategoryMode
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | ShowAll | 0 | Show all values. |
|   | ShowFiltered | 1 | Show filtered values only. Categories that contain no data after filtering will be removed. Most axes have this as default. |
|   | ShowFilteredRange | 2 | Show filtered range of values. Empty categories at the beginning and end of the scale will be removed. Empty categories in between categories with data are kept. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)