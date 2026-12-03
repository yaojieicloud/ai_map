# CategoryMode Enumeration

| CategoryMode Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Enumeration controlling how a categorical axis responds to filtering.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)