# RowSelectionCombine Method

| RowSelectionCombine Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Combine using the specifiedoperationtwo row 

            selections to create a new combined

            row selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[RowSelection Class](T_Spotfire_Dxp_Data_RowSelection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)