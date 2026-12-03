# RelatedRowsPropagation Enumeration

| RelatedRowsPropagation Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The behavior for propagation of filter selections between
            related tables. This is used in[DataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)