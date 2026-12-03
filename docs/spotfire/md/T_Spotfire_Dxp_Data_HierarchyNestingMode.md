# HierarchyNestingMode Enumeration

| HierarchyNestingMode Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Determines how each level in the Hierarchy should relate   
            to the next level.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)