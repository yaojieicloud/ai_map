# HierarchyNestingMode Enumeration

| HierarchyNestingMode Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Determines how each level in the Hierarchy should relate   
            to the next level.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public enum HierarchyNestingMode
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Nested | 0 | Each node only has children that actually exists in the data. |
|   | Cross | 1 | Each node has all possible children that exists in the next level. This means that for some nodes where will be not be any rows mapped. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)