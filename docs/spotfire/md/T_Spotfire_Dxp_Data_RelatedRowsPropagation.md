# RelatedRowsPropagation Enumeration

| RelatedRowsPropagation Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
The behavior for propagation of filter selections between
            related tables. This is used in[DataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public enum RelatedRowsPropagation
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | OnlyMatching | 0 | Propagate rows from the other table and set non matching rows (rows that did not match in the relation) to not included. |
|   | IncludeNonMatching | 1 | Propagate rows from the other table and set non matching rows (rows that did not match in the relation) to included. |
|   | Ignore | 2 | Do not propagate rows between the related tables. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)