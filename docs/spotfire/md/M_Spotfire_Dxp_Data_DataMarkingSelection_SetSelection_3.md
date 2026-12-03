# DataMarkingSelectionSetSelection Method (String, DataTable, DataSelectionOperation)

| DataMarkingSelectionSetSelection Method (String, DataTable, DataSelectionOperation) | Spotfire 15.1 API Reference |
| --- | --- |
Set the marking selection for a given table.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void SetSelection( string whereClause, DataTable dataTable, DataSelectionOperation dataSelectionOperation )
```

##### Parameters
whereClauseType:SystemStringAn expression string with conditions for the data columns used to set the marking. For more information, see the documentation for the Spotfire Expression Language.dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The table to set the selection on.dataSelectionOperationType:[Spotfire.Dxp.DataDataSelectionOperation](T_Spotfire_Dxp_Data_DataSelectionOperation.md)The operation to use when

            combining this selection with previously set selections.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[DataMarkingSelection Class](T_Spotfire_Dxp_Data_DataMarkingSelection.md)SetSelection Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)