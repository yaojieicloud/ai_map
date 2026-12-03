# CategoryMode Enumeration

| CategoryMode Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Enumeration controlling how a categorical axis responds to filtering.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)