# DataTableGenerateSourceView Method

| DataTableGenerateSourceView Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Generates a[SourceView](T_Spotfire_Dxp_Data_SourceView.md)representing[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s performed to construct this data table.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)