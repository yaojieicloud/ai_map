# DataMarkingSelectionSetSelection Method (RowSelection, DataTable, DataSelectionOperation)

| DataMarkingSelectionSetSelection Method (RowSelection, DataTable, DataSelectionOperation) | Spotfire 15.1 API Reference |
| --- | --- |
Set the marking selection for a given table.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void SetSelection( RowSelection rowMask, DataTable dataTable, DataSelectionOperation dataSelectionOperation )
```

##### Parameters
rowMaskType:[Spotfire.Dxp.DataRowSelection](T_Spotfire_Dxp_Data_RowSelection.md)The row selection to set.dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The table to set the selection on.dataSelectionOperationType:[Spotfire.Dxp.DataDataSelectionOperation](T_Spotfire_Dxp_Data_DataSelectionOperation.md)The operation to use when

            combining this selection with previously set selections.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataMarkingSelection Class](T_Spotfire_Dxp_Data_DataMarkingSelection.md)SetSelection Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)