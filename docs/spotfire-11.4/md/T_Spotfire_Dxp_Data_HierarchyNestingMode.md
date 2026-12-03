# HierarchyNestingMode Enumeration

| HierarchyNestingMode Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Determines how each level in the Hierarchy should relate   
            to the next level.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)