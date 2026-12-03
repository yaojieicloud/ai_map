# DataTableGenerateSourceView Method

| DataTableGenerateSourceView Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Generates a[SourceView](T_Spotfire_Dxp_Data_SourceView.md)representing[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s performed to construct this data table.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)