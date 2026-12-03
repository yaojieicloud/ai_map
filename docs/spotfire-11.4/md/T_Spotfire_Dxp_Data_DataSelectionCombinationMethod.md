# DataSelectionCombinationMethod Enumeration

| DataSelectionCombinationMethod Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Defines how to combine data selections.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(9, 0)] public enum DataSelectionCombinationMethod
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Intersection | 0 | The data selections shall be combined by intersection (AND). Only rows included in all of the combined selections are included in the resulting selection. |
|   | Union | 1 | The data selections shall be combined by union (inclusive OR). Rows included in one or more of the combined selections are included in the resulting selection. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)