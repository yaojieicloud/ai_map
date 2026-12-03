# RowSelectionCombine Method

| RowSelectionCombine Method | Spotfire 15.1 API Reference |
| --- | --- |
Combine using the specifiedoperationtwo row 

            selections to create a new combined

            row selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static RowSelection Combine( RowSelection selection1, RowSelection selection2, DataSelectionOperation operation )
```

##### Parameters
selection1Type:[Spotfire.Dxp.DataRowSelection](T_Spotfire_Dxp_Data_RowSelection.md)The first selection.selection2Type:[Spotfire.Dxp.DataRowSelection](T_Spotfire_Dxp_Data_RowSelection.md)The second selection.operationType:[Spotfire.Dxp.DataDataSelectionOperation](T_Spotfire_Dxp_Data_DataSelectionOperation.md)The operation that should be used

            to combine the selections.
##### Return Value
Type:[RowSelection](T_Spotfire_Dxp_Data_RowSelection.md)The combined selection.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[RowSelection Class](T_Spotfire_Dxp_Data_RowSelection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)