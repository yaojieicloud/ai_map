# RelatedRowsPropagation Enumeration

| RelatedRowsPropagation Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
The behavior for propagation of filter selections between
            related tables. This is used in[DataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)