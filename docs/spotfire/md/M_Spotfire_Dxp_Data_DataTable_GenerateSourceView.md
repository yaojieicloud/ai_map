# DataTableGenerateSourceView Method

| DataTableGenerateSourceView Method | Spotfire 15.1 API Reference |
| --- | --- |
Generates a[SourceView](T_Spotfire_Dxp_Data_SourceView.md)representing[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s performed to construct this data table.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public SourceView GenerateSourceView()
```

##### Return Value
Type:[SourceView](T_Spotfire_Dxp_Data_SourceView.md)A generated[SourceView](T_Spotfire_Dxp_Data_SourceView.md).
## Remarks

---
The object returned is only valid as long as the data table structure is not modified,

            i.e. as long as the set of[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s is the same.

            Examples of invalidating modifications include adding rows/columns or transformations.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)