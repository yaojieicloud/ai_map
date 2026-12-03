# DataSelectionTryGetSelectionExpression Method

| DataSelectionTryGetSelectionExpression Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the selection expression.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetSelectionExpression( DataTable dataTable, out string expression )
```

##### Parameters
dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The table to get the selection from.expressionType:SystemStringThe selection expression.
##### Return Value
Type:BooleanTrue if the expression could be retrieved; false otherwise.

            The method will fail if the selection contains index sets.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[DataSelection Class](T_Spotfire_Dxp_Data_DataSelection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)